"""Render trial evidence into a readable, linked report."""

import json
from pathlib import Path


def render_report(directory):
    root = Path(directory)
    rows = []
    for result in sorted(root.glob("*/result.json")):
        row = json.loads(result.read_text())
        row["events_path"] = str(
            result.parent.relative_to(root) / "runs" / row["run_id"] / "events.jsonl"
        )
        rows.append(row)
    (root / "results.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
    )
    lines = [
        "# Результаты оценки",
        "",
        f"Сохранено попыток: {len(rows)}. Неудачные попытки включены.",
        "",
        "| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for case in sorted({r["case_id"] for r in rows}):
        for variant in sorted({r["variant"] for r in rows}):
            group = [
                r for r in rows if r["case_id"] == case and r["variant"] == variant
            ]
            values = [
                sum(r[k] or 0 for r in group) for k in ["input_tokens", "output_tokens"]
            ]
            lines.append(
                f"| {case} | {variant} | {sum(r['outcome_pass'] for r in group)} | {len(group)} | {values[0]} | {values[1]} | {sum(r['usage_completeness'] == 'complete' for r in group)} |"
            )
    lines += [
        "",
        "Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.",
        "",
        "## Все попытки",
        "",
        "| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |",
        "|---|---|---:|---|---|---:|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['case_id']} | {r['variant']} | {r['trial']} | {r['outcome_pass']} | {r['routing_pass_or_na']} | {r['total_tokens']} | {r['error'] or '—'} | [Журнал]({r['events_path']}) |"
        )
    pair = [r for r in rows if r["case_id"] == "bug-from-mcp" and r["trial"] == 1]
    lines += ["", "## Разбор первой пары", ""]
    for r in pair:
        lines.append(
            f"Версия {r['variant']}: результат {r['outcome_pass']}; загрузки скиллов {json.dumps(r['skills'], ensure_ascii=False)}; вызовы {json.dumps(r['tools'], ensure_ascii=False)}; токены {r['total_tokens']}. [События]({r['events_path']})."
        )
    groups = {
        variant: [r for r in rows if r["variant"] == variant]
        for variant in {r["variant"] for r in rows}
    }
    lines += ["", "## Вывод", ""]
    for variant, group in sorted(groups.items()):
        lines.append(
            f"{variant}: {sum(r['outcome_pass'] for r in group)} успешных из {len(group)}; ошибок выбора скилла {sum(r['routing_pass_or_na'] is False for r in group)}; известных total tokens {sum(r['total_tokens'] or 0 for r in group)}."
        )
    if "A" in groups and "B" in groups:
        better = sum(r["outcome_pass"] for r in groups["B"]) > sum(
            r["outcome_pass"] for r in groups["A"]
        )
        lines.append(
            "На этом наборе суммарное число успешных попыток со скиллами "
            + ("выше." if better else "не выше.")
        )
    lines.append(
        "Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно."
    )
    (root / "summary.md").write_text("\n".join(lines) + "\n")
    return rows
