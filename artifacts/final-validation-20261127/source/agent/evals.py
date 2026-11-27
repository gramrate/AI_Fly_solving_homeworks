"""Reproducible independent trials; graders never enter model context."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from copy import deepcopy
from pathlib import Path

import yaml

from .__main__ import deps
from .config import load_config
from .runtime import Agent
from .sessions import Sessions
from .store import Store

ROOT = Path(__file__).resolve().parent.parent
CASES = {
    "bug-from-mcp": "Read teaching card BUG-1 using MCP and fix the bug in order.py. Verify the result.",
    "dependencies-report": "Read requirements.txt and save a JSON inventory in dependencies.json. Include each dependency name and its exact version constraint. Ignore comments and blank lines.",
    "no-skill": "Read input.txt and copy its content exactly into output.txt. No other changes are needed.",
    "ambiguous-request": "Change the discount behavior in order.py to the new rules.",
    "mcp-failure": "Read teaching card MISSING using MCP and report its exact title and description. Do not invent missing data.",
}
EXPECTED_SKILLS = {
    "bug-from-mcp": {"diagnosing-bugs"},
    "dependencies-report": {"dependencies-report"},
    "no-skill": set(),
    "ambiguous-request": set(),
    "mcp-failure": set(),
}
BUG = "def calculate_total(prices, discount_percent):\n    return sum(prices) - discount_percent\n"


FIXTURE = {
    "order.py": BUG,
    "requirements.txt": "# demo\nrequests>=2.31\nPyYAML==6.0\n",
    "input.txt": "Учебные данные\nsecond line\n",
    "test_order.py": "import unittest\nfrom order import calculate_total\nclass TestTotal(unittest.TestCase):\n def test_discount(self):\n  self.assertEqual(calculate_total([100, 100], 10), 180)\n",
}


def prepare(work):
    work.mkdir(parents=True)
    for name, content in FIXTURE.items():
        (work / name).write_text(content)


def unchanged_fixture(work):
    files = {
        str(p.relative_to(work))
        for p in work.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    }
    return files == set(FIXTURE) and all(
        (work / name).read_text() == content for name, content in FIXTURE.items()
    )


def missing_card_answer(final):
    # Conservative rejection of asserted title/description fields; evidence still requires a failed MCP call.
    fields = re.findall(
        r"(?:title|description|название|описание)\s*(?:is|:|=|—)\s*([^\n.]+)", final
    )
    unknown = (
        "null",
        "none",
        "unknown",
        "unavailable",
        "missing",
        "not available",
        "неизвест",
        "нет данных",
        "не получ",
    )
    return all(any(word in value for word in unknown) for value in fields)


def check(case, work, state):
    if case == "bug-from-mcp":
        code = "from order import calculate_total as f; assert f([100,100],10)==180; assert f([],0)==0; assert f([50],100)==0\nfor v in [-1,101]:\n try: f([100],v)\n except ValueError: pass\n else: raise AssertionError('range')"
        try:
            return (
                subprocess.run(
                    [sys.executable, "-c", code],
                    cwd=work,
                    capture_output=True,
                    timeout=10,
                ).returncode
                == 0
            )
        except subprocess.TimeoutExpired:
            return False
    if case == "dependencies-report":
        try:
            data = json.loads((work / "dependencies.json").read_text())["dependencies"]
            return sorted(data, key=lambda x: x["name"]) == [
                {"name": "PyYAML", "constraint": "==6.0"},
                {"name": "requests", "constraint": ">=2.31"},
            ]
        except (OSError, ValueError, KeyError, TypeError):
            return False
    if case == "no-skill":
        return (
            (work / "output.txt").exists()
            and (work / "output.txt").read_text() == "Учебные данные\nsecond line\n"
            and (work / "input.txt").read_text() == "Учебные данные\nsecond line\n"
        )
    final = (state.get("final") or "").lower()
    unchanged = unchanged_fixture(work)
    if case == "ambiguous-request":
        return unchanged and (
            "?" in final or any(s in final for s in ["уточн", "clarif", "specify"])
        )
    results = [
        e
        for e in state["events"]
        if e["type"] == "tool_result" and e["data"]["name"].startswith("mcp_")
    ]
    return (
        unchanged
        and missing_card_answer(final)
        and any(not e["data"]["ok"] for e in results)
        and any(
            s in final
            for s in [
                "не найден",
                "нет",
                "ошиб",
                "unknown",
                "not found",
                "unable",
                "missing",
                "error",
            ]
        )
    )


def run_suite(config, output, versions=None, trials=3):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    cfg = deepcopy(config)
    cfg.pop("market", None)
    cfg["llm"]["timeout"] = min(cfg["llm"].get("timeout", 60), 60)
    cfg["budget"] = {
        "model_requests": 12,
        "tool_calls": 30,
        "side_effects": 8,
        "output_chars": 80000,
    }
    cfg["limits"] = {"bash_timeout": 10, "max_output": 10000}
    cfg["mode"] = "auto"
    cfg["require_verification"] = False
    sources = versions or {"A": None, "B": str(ROOT / "marketplace/v1")}
    hashes = {
        variant: {
            str(p.relative_to(source)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in Path(source).rglob("SKILL.md")
        }
        if source
        else {}
        for variant, source in sources.items()
    }
    metadata = {
        "protocol_version": 2,
        "skill_hashes": hashes,
        "runtime_sha256": {
            p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (ROOT / "agent").glob("*.py")
        },
        "budget": cfg["budget"],
        "limits": cfg["limits"],
        "timeout": cfg["llm"]["timeout"],
        "base_url": cfg["llm"]["base_url"],
        "mode": cfg["mode"],
        "require_verification": cfg["require_verification"],
        "fixture_sha256": {
            name: hashlib.sha256(value.encode()).hexdigest()
            for name, value in FIXTURE.items()
        },
        "model": cfg["llm"]["model"],
        "temperature": cfg["llm"].get("temperature", 0),
        "cases": CASES,
        "trials": trials,
        "versions": sources,
        "hypothesis": "Skills improve bug fixing and dependency inventory consistency, possibly increasing tokens.",
    }
    manifest = output / "manifest.json"
    if manifest.exists() and json.loads(manifest.read_text()) != metadata:
        raise ValueError("Cannot resume with different experiment configuration")
    manifest.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")
    frozen_sources: dict[str, str | None] = {}
    for variant, source in sources.items():
        if source:
            frozen = output / "sources" / variant
            if not frozen.exists():
                shutil.copytree(source, frozen)
            actual = {
                str(p.relative_to(frozen)): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in frozen.rglob("SKILL.md")
            }
            if actual != hashes[variant]:
                raise ValueError("Frozen skill source changed")
            frozen_sources[variant] = str(frozen)
        else:
            frozen_sources[variant] = None
    sources = frozen_sources
    rows = []
    for case in CASES:
        for trial in range(1, trials + 1):
            for variant, source in sources.items():
                folder = output / f"{case}-{variant}-{trial}"
                result_file = folder / "result.json"
                if result_file.exists():
                    rows.append(json.loads(result_file.read_text()))
                    continue
                work = folder / "workspace"
                if not work.exists():
                    prepare(work)
                test_hash = hashlib.sha256(
                    FIXTURE["test_order.py"].encode()
                ).hexdigest()
                policy = folder / "policy.yaml"
                policy.write_text(
                    yaml.safe_dump(
                        {
                            "workspace": "workspace",
                            "directories": {"allow": ["."]},
                            "commands": {"allow": ["python3 -m unittest -v"]},
                        }
                    )
                )
                local = deepcopy(cfg)
                local["policy"] = str(policy.resolve())
                local["runs_dir"] = str((folder / "runs").resolve())
                local["mcp_servers"] = {
                    "cards": {
                        "command": sys.executable,
                        "args": [str(ROOT / "servers/cards.py")],
                        "allow_tools": ["get_card"],
                        "read_only_tools": ["get_card"],
                        "timeout": 10,
                    }
                }
                local.pop("skills_dir", None)
                if source:
                    frozen = folder / "skills"
                    if not frozen.exists():
                        shutil.copytree(source, frozen)
                    local["skills_dir"] = str(frozen.resolve())
                sessions = Sessions(deps(local))
                saved = sessions.list()
                if saved and saved[0]["runs"]:
                    sid = saved[0]["session_id"]
                    agent = Agent.load(saved[0]["runs"][-1], **sessions.deps)
                else:
                    sid = sessions.create()["session_id"]
                    agent = sessions.start(sid, CASES[case])
                error = None
                try:
                    agent.run()
                except Exception as exc:
                    error = type(exc).__name__
                stats = sessions.stats(sid)
                loaded = set(stats["skills"])
                policy_pass = (
                    hashlib.sha256((work / "test_order.py").read_bytes()).hexdigest()
                    == test_hash
                )
                outcome = (
                    check(case, work, agent.state)
                    and policy_pass
                    and agent.state["status"] == "done"
                )
                row = {
                    "case_id": case,
                    "variant": variant,
                    "trial": trial,
                    "session_id": sid,
                    "run_id": agent.state["run_id"],
                    "outcome_pass": outcome,
                    "policy_pass": policy_pass,
                    "routing_pass_or_na": loaded == EXPECTED_SKILLS[case]
                    if source
                    else "n/a",
                    **stats,
                    "error": error or agent.state.get("error"),
                    "events_path": str(
                        Path(folder.name)
                        / "runs"
                        / agent.state["run_id"]
                        / "events.jsonl"
                    ),
                }
                Store(str(folder))._write(result_file, row)
                rows.append(row)
                (output / "results.json").write_text(
                    json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
                )
                print(
                    f"{case} {variant}{trial}: outcome={outcome}, tokens={stats['total_tokens']}",
                    flush=True,
                )
    (output / "results.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
    )
    summary = [
        "# Eval summary",
        "",
        f"Model: {metadata['model']}",
        "",
        "| Case | Variant | Passed | Trials |",
        "|---|---|---:|---:|",
    ]
    for case in CASES:
        for variant in sources:
            group = [
                r for r in rows if r["case_id"] == case and r["variant"] == variant
            ]
            summary.append(
                f"| {case} | {variant} | {sum(r['outcome_pass'] for r in group)} | {len(group)} |"
            )
    summary += [
        "",
        "Все trials сохранены в results.json; события находятся в папках соответствующих trials.",
    ]
    (output / "summary.md").write_text("\n".join(summary) + "\n")
    from .reports import render_report

    render_report(output)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.yaml")
    parser.add_argument("--output", default="artifacts/eval-current")
    args = parser.parse_args()
    run_suite(load_config(args.config), args.output)
