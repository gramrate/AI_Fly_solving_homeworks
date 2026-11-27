"""Evidence-based diagnostics; repeated calls alone are not waste."""

from collections import defaultdict

from .events import summarize


def diagnose(events):
    runs = defaultdict(list)
    for event in events:
        runs[event["run_id"]].append(event)
    findings = []
    for rid, history in runs.items():
        errors = defaultdict(list)
        unverified = []
        for event in history:
            data = event["data"]
            if event["type"] == "tool_result":
                if not data.get("ok"):
                    errors[data["name"]].append(event["id"])
                if data.get("changes"):
                    unverified.append(event["id"])
                if data["name"] == "bash" and data.get("ok"):
                    unverified = []
        for name, ids in errors.items():
            if len(ids) >= 2:
                findings.append(
                    {
                        "run_id": rid,
                        "kind": "repeated_errors",
                        "event_ids": ids,
                        "count": len(ids),
                        "interpretation": f"Повторные ошибки {name}; причина требует проверки.",
                        "suggestion": "Проверить аргументы, доступ и стратегию повторных попыток.",
                    }
                )
        if unverified and any(e["type"] == "run_finished" for e in history):
            findings.append(
                {
                    "run_id": rid,
                    "kind": "unverified_changes",
                    "event_ids": unverified,
                    "count": len(unverified),
                    "interpretation": "После изменений не зафиксирована успешная проверка bash.",
                    "suggestion": "Добавить проверку результата после последнего изменения.",
                }
            )
    return {
        "stats": summarize(events),
        "runs": {rid: summarize(es) for rid, es in runs.items()},
        "findings": findings,
        "limitations": "Успешный bash не доказывает полноту тестов. Лишние токены не оцениваются.",
        "doctor_usage": {
            "input_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0,
            "method": "rules",
        },
    }
