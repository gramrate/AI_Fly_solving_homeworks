"""Evaluate an isolated skill candidate before changing the installed copy."""

import hashlib
import json
import shutil
from datetime import UTC
from pathlib import Path
from typing import Any

from .evals import run_suite
from .events import append, config_secrets, redact
from .market import Market, decide_update


def evaluate_update(config, source, installed, name, output):
    market = Market(source, installed)
    entry = market.install(name, candidate=True)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    old, new = output / "old", output / "new"
    if not old.exists():
        old.mkdir()
        new.mkdir()
        for folder in Path(installed).iterdir():
            if (
                folder.is_dir()
                and not folder.name.startswith(".")
                and (folder / "SKILL.md").exists()
            ):
                shutil.copytree(folder, old / folder.name)
                shutil.copytree(folder, new / folder.name)
        shutil.copyfile(
            Path(installed) / ".candidates" / name / "SKILL.md", new / name / "SKILL.md"
        )
    if (
        hashlib.sha256((new / name / "SKILL.md").read_bytes()).hexdigest()
        != entry["sha256"]
    ):
        raise ValueError(
            "Candidate differs from frozen evaluation version; use a new comparison directory"
        )
    rows = run_suite(
        config, output / "eval", {"old": str(old.resolve()), "new": str(new.resolve())}
    )
    decision = decide_update(
        [r for r in rows if r["variant"] == "old"],
        [r for r in rows if r["variant"] == "new"],
    )
    decision.update({"skill": name, "candidate_sha256": entry["sha256"]})
    (output / "decision.json").write_text(
        json.dumps(decision, ensure_ascii=False, indent=2) + "\n"
    )
    decision["applied"] = market.promote(name, decision)
    (output / "decision.json").write_text(
        json.dumps(decision, ensure_ascii=False, indent=2) + "\n"
    )
    return decision


def check_market(config):
    from datetime import datetime

    settings = config.get("market", {})
    if not settings.get("enabled", False):
        return {"checked": False, "reason": "disabled"}
    market = Market(settings["source"], config["skills_dir"])
    result: dict[str, Any] = {
        "checked": True,
        "time": datetime.now(UTC).isoformat(),
        "new": [],
        "updates": [],
        "errors": [],
        "revisions": [],
    }
    try:
        for item in market.status():
            if not item["installed"]:
                result["new"].append(item["name"])
            elif item["update_available"]:
                result["updates"].append(item["name"])
                revision = {
                    "name": item["name"],
                    "old_sha256": item["installed"]["sha256"],
                    "new_sha256": item["sha256"],
                    "result": "available",
                }
                result["revisions"].append(revision)
                if settings.get("auto_update", False):
                    output = (
                        Path(config["runs_dir"])
                        / "updates"
                        / item["name"]
                        / item["sha256"]
                    )
                    saved = (
                        json.loads((output / "decision.json").read_text())
                        if (output / "decision.json").exists()
                        else None
                    )
                    if (
                        saved is None
                        or saved.get("accepted")
                        and not saved.get("applied")
                    ):
                        saved = evaluate_update(
                            config,
                            settings["source"],
                            config["skills_dir"],
                            item["name"],
                            output,
                        )
                    revision["decision"] = saved
    except (OSError, ValueError) as exc:
        result["errors"].append(str(exc))
    result = redact(result, config_secrets(config))
    market.store._write(Path(config["runs_dir"]) / "market-check.json", result)
    history: dict[str, Any] = {"session_id": None, "run_id": None, "events": []}
    append(history, "market_checked", result, config_secrets(config))
    event = history["events"][0]
    market.store._write(
        Path(config["runs_dir"]) / "market-events" / (event["id"] + ".json"), event
    )
    return result
