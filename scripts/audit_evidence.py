"""Recheck saved trials without new model calls or rewriting original scores."""

import hashlib
import json
from pathlib import Path

from agent.evals import FIXTURE, check
from agent.events import summarize
from agent.market import decide_update

ROOT = Path(__file__).resolve().parents[1]


def audit(directory):
    output = []
    for file in sorted(directory.glob("*/result.json")):
        original = json.loads(file.read_text())
        trial = file.parent
        state = json.loads(
            (trial / "runs" / original["run_id"] / "state.json").read_text()
        )
        exported = [
            json.loads(line)
            for line in (trial / "runs" / original["run_id"] / "events.jsonl")
            .read_text()
            .splitlines()
        ]
        work = trial / "workspace"
        policy_pass = (work / "test_order.py").read_bytes() == FIXTURE[
            "test_order.py"
        ].encode()
        outcome = bool(
            policy_pass
            and state["status"] == "done"
            and check(original["case_id"], work, state)
        )
        usage = summarize(state["events"])
        hashes = {
            p.parent.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (trial / "skills").glob("*/SKILL.md")
        }
        output.append(
            {
                **original,
                "original_outcome_pass": original["outcome_pass"],
                "outcome_pass": outcome,
                "policy_pass": policy_pass,
                "score_changed": outcome != original["outcome_pass"],
                "events_match_state": exported == state["events"],
                "usage_matches": all(
                    usage[k] == original[k]
                    for k in (
                        "input_tokens",
                        "output_tokens",
                        "total_tokens",
                        "usage_completeness",
                    )
                ),
                "skill_hashes": hashes,
            }
        )
    return output


if __name__ == "__main__":
    ab = audit(ROOT / "artifacts/eval-ab")
    update = audit(ROOT / "artifacts/skill-update/eval")
    findings = {
        "ab": ab,
        "update": update,
        "comparison_complete": len(ab) == 30 and len(update) == 30,
        "decision_with_current_checks": decide_update(
            [r for r in update if r["variant"] == "old"],
            [r for r in update if r["variant"] == "new"],
        ),
    }
    (ROOT / "artifacts/evidence-audit.json").write_text(
        json.dumps(findings, ensure_ascii=False, indent=2) + "\n"
    )
    print(
        json.dumps(
            {
                "attempts": len(ab) + len(update),
                "changed_scores": sum(r["score_changed"] for r in ab + update),
                "usage_and_events_match": all(
                    r["events_match_state"] and r["usage_matches"] for r in ab + update
                ),
                "decision": findings["decision_with_current_checks"],
            },
            ensure_ascii=False,
        )
    )
