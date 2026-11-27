"""Restricted local skill catalog and explicit candidate promotion."""

import hashlib
import json
import re
import shutil
import tempfile
from collections import Counter
from pathlib import Path

from .skills import discover
from .store import Store


class Market:
    def __init__(self, source, installed):
        self.source = Path(source).resolve()
        self.installed = Path(installed)
        self.installed.mkdir(parents=True, exist_ok=True)
        self.store = Store(str(self.installed))

    def catalog(self):
        data = json.loads((self.source / "catalog.json").read_text())
        entries = data.get("skills") if isinstance(data, dict) else None
        if not isinstance(entries, list):
            raise ValueError("catalog must contain skills array")
        seen = set()
        for entry in entries:
            if not isinstance(entry, dict) or not all(
                isinstance(entry.get(k), str)
                for k in ("name", "version", "path", "sha256")
            ):
                raise ValueError("invalid catalog entry")
            name = entry["name"]
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or name in seen:
                raise ValueError("invalid or duplicate skill name")
            seen.add(name)
        return entries

    def install(self, name, candidate=False):
        entry = next((x for x in self.catalog() if x["name"] == name), None)
        if entry is None:
            raise ValueError("unknown skill")
        directory = self.source / entry["path"]
        if directory.is_symlink() or not directory.resolve().is_relative_to(
            self.source
        ):
            raise ValueError("package outside catalog")
        source = directory / "SKILL.md"
        if source.is_symlink():
            raise ValueError("symlink package")
        content = source.read_bytes()
        sha = hashlib.sha256(content).hexdigest()
        if sha != entry["sha256"]:
            raise ValueError("package hash mismatch")
        # Only instruction files are supported; no scripts or unverified resources copied.
        with tempfile.TemporaryDirectory(dir=self.installed) as tmp:
            temp = Path(tmp) / name
            temp.mkdir()
            (temp / "SKILL.md").write_bytes(content)
            skills, errors = discover(tmp)
            if errors or name not in skills:
                raise ValueError("invalid SKILL.md")
            target = self.installed / (".candidates" if candidate else ".") / name
            if target.is_symlink():
                raise ValueError("symlink target")
            target.mkdir(parents=True, exist_ok=True)
            existing = target / "SKILL.md"
            if existing.exists() and existing.read_bytes() != content:
                shutil.copyfile(existing, target / "PREVIOUS.md")
                if (target / "version.json").exists():
                    shutil.copyfile(
                        target / "version.json", target / "previous-version.json"
                    )
            (target / "SKILL.tmp").write_bytes(content)
            (target / "SKILL.tmp").replace(existing)
            self.store._write(
                target / "version.json", {**entry, "source": str(self.source)}
            )
        return entry

    def status(self):
        entries = self.catalog()
        for item in entries:
            path = self.installed / item["name"] / "version.json"
            installed = json.loads(path.read_text()) if path.exists() else None
            item["installed"] = installed
            item["rollback_available"] = (
                self.installed / item["name"] / "PREVIOUS.md"
            ).exists()
            item["update_available"] = bool(
                installed and installed["sha256"] != item["sha256"]
            )
        return entries

    def promote(self, name, decision):
        if not decision.get("accepted"):
            return False
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            raise ValueError("invalid name")
        candidate = self.installed / ".candidates" / name
        target = self.installed / name
        if candidate.is_symlink() or target.is_symlink():
            raise ValueError("symlink package")
        meta = json.loads((candidate / "version.json").read_text())
        content = (candidate / "SKILL.md").read_bytes()
        if decision.get("candidate_sha256") != meta["sha256"]:
            raise ValueError("decision does not match candidate")
        if hashlib.sha256(content).hexdigest() != meta["sha256"]:
            raise ValueError("candidate changed after validation")
        if not target.is_dir():
            raise ValueError("original installation missing")
        # Retry after content replacement must not replace the rollback copy with the candidate.
        if (target / "SKILL.md").read_bytes() != content:
            shutil.copyfile(target / "SKILL.md", target / "PREVIOUS.md")
            shutil.copyfile(target / "version.json", target / "previous-version.json")
            (target / "SKILL.tmp").write_bytes(content)
            (target / "SKILL.tmp").replace(target / "SKILL.md")
        self.store._write(target / "version.json", meta)
        self.store._write(target / "decision.json", decision)
        return True

    def rollback(self, name):
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            raise ValueError("invalid name")
        target = self.installed / name
        if target.is_symlink():
            raise ValueError("symlink target")
        previous = target / "PREVIOUS.md"
        if not previous.exists():
            raise ValueError("no previous version")
        (target / "SKILL.tmp").write_bytes(previous.read_bytes())
        (target / "SKILL.tmp").replace(target / "SKILL.md")
        metadata = target / "previous-version.json"
        if metadata.exists():
            self.store._write(target / "version.json", json.loads(metadata.read_text()))
        previous.unlink()
        metadata.unlink(missing_ok=True)


def decide_update(old, new):
    expected_cases = {
        "bug-from-mcp",
        "dependencies-report",
        "no-skill",
        "ambiguous-request",
        "mcp-failure",
    }
    expected = {(case, trial) for case in expected_cases for trial in (1, 2, 3)}
    if (
        len(old) != 15
        or len(new) != 15
        or any(
            {(r.get("case_id"), r.get("trial")) for r in rows} != expected
            for rows in (old, new)
        )
    ):
        return {"accepted": False, "reason": "incomplete comparison"}
    if Counter(r["case_id"] for r in old) != Counter(r["case_id"] for r in new):
        return {"accepted": False, "reason": "scenario mismatch"}
    for row in old + new:
        tokens = row.get("total_tokens")
        if (
            row.get("usage_completeness") != "complete"
            or not isinstance(tokens, int)
            or tokens < 0
        ):
            return {"accepted": False, "reason": "incomplete usage"}
        if not row.get("policy_pass", False):
            return {"accepted": False, "reason": "policy failure"}
    for case in {r["case_id"] for r in old}:
        before = sum(bool(r["outcome_pass"]) for r in old if r["case_id"] == case)
        after = sum(bool(r["outcome_pass"]) for r in new if r["case_id"] == case)
        if after < before:
            return {"accepted": False, "reason": f"quality regression: {case}"}
    if sum(r["total_tokens"] for r in new) > 1.2 * sum(r["total_tokens"] for r in old):
        return {"accepted": False, "reason": "token increase exceeds 20%"}
    return {
        "accepted": True,
        "reason": "no per-scenario regression; token increase within 20%",
    }
