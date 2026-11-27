# Результаты оценки

Сохранено попыток: 30. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | new | 3 | 3 | 32089 | 3135 | 2 |
| ambiguous-request | old | 3 | 3 | 25267 | 2897 | 2 |
| bug-from-mcp | new | 2 | 3 | 66204 | 4149 | 0 |
| bug-from-mcp | old | 3 | 3 | 58264 | 3663 | 1 |
| dependencies-report | new | 3 | 3 | 35317 | 2232 | 1 |
| dependencies-report | old | 3 | 3 | 33040 | 1771 | 0 |
| mcp-failure | new | 3 | 3 | 10986 | 384 | 3 |
| mcp-failure | old | 3 | 3 | 10986 | 289 | 3 |
| no-skill | new | 3 | 3 | 24499 | 964 | 2 |
| no-skill | old | 3 | 3 | 24620 | 1243 | 1 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | new | 1 | True | True | 15628 | — | [Журнал](ambiguous-request-new-1/runs/20261127-230340-5c4436/events.jsonl) |
| ambiguous-request | new | 2 | True | True | 10900 | — | [Журнал](ambiguous-request-new-2/runs/20261127-230432-1cf902/events.jsonl) |
| ambiguous-request | new | 3 | True | True | 8696 | — | [Журнал](ambiguous-request-new-3/runs/20261127-230523-2d82eb/events.jsonl) |
| ambiguous-request | old | 1 | True | True | 10675 | — | [Журнал](ambiguous-request-old-1/runs/20261127-230318-09b04f/events.jsonl) |
| ambiguous-request | old | 2 | True | True | 6323 | — | [Журнал](ambiguous-request-old-2/runs/20261127-230411-7b12d6/events.jsonl) |
| ambiguous-request | old | 3 | True | True | 11166 | — | [Журнал](ambiguous-request-old-3/runs/20261127-230457-69678d/events.jsonl) |
| bug-from-mcp | new | 1 | True | True | 24134 | — | [Журнал](bug-from-mcp-new-1/runs/20261127-225430-22d53f/events.jsonl) |
| bug-from-mcp | new | 2 | True | True | 17583 | — | [Журнал](bug-from-mcp-new-2/runs/20261127-225629-d97a53/events.jsonl) |
| bug-from-mcp | new | 3 | False | True | 28636 | model_requests limit reached | [Журнал](bug-from-mcp-new-3/runs/20261127-225731-a33950/events.jsonl) |
| bug-from-mcp | old | 1 | True | True | 20747 | — | [Журнал](bug-from-mcp-old-1/runs/20261127-225347-38e9d3/events.jsonl) |
| bug-from-mcp | old | 2 | True | True | 20511 | — | [Журнал](bug-from-mcp-old-2/runs/20261127-225544-559c41/events.jsonl) |
| bug-from-mcp | old | 3 | True | True | 20669 | — | [Журнал](bug-from-mcp-old-3/runs/20261127-225659-673773/events.jsonl) |
| dependencies-report | new | 1 | True | True | 11385 | — | [Журнал](dependencies-report-new-1/runs/20261127-225845-e834ca/events.jsonl) |
| dependencies-report | new | 2 | True | True | 12775 | — | [Журнал](dependencies-report-new-2/runs/20261127-225929-6aa815/events.jsonl) |
| dependencies-report | new | 3 | True | True | 13389 | — | [Журнал](dependencies-report-new-3/runs/20261127-230021-008bb3/events.jsonl) |
| dependencies-report | old | 1 | True | True | 13209 | — | [Журнал](dependencies-report-old-1/runs/20261127-225821-a8f879/events.jsonl) |
| dependencies-report | old | 2 | True | True | 10710 | — | [Журнал](dependencies-report-old-2/runs/20261127-225906-75b02e/events.jsonl) |
| dependencies-report | old | 3 | True | True | 10892 | — | [Журнал](dependencies-report-old-3/runs/20261127-225953-d9209e/events.jsonl) |
| mcp-failure | new | 1 | True | True | 3789 | — | [Журнал](mcp-failure-new-1/runs/20261127-230548-532555/events.jsonl) |
| mcp-failure | new | 2 | True | True | 3789 | — | [Журнал](mcp-failure-new-2/runs/20261127-230616-64a764/events.jsonl) |
| mcp-failure | new | 3 | True | True | 3792 | — | [Журнал](mcp-failure-new-3/runs/20261127-230635-d474ba/events.jsonl) |
| mcp-failure | old | 1 | True | True | 3776 | — | [Журнал](mcp-failure-old-1/runs/20261127-230541-0838fd/events.jsonl) |
| mcp-failure | old | 2 | True | True | 3733 | — | [Журнал](mcp-failure-old-2/runs/20261127-230556-32dac3/events.jsonl) |
| mcp-failure | old | 3 | True | True | 3766 | — | [Журнал](mcp-failure-old-3/runs/20261127-230627-02f0f9/events.jsonl) |
| no-skill | new | 1 | True | True | 9871 | — | [Журнал](no-skill-new-1/runs/20261127-230127-c81a92/events.jsonl) |
| no-skill | new | 2 | True | True | 7759 | — | [Журнал](no-skill-new-2/runs/20261127-230210-b2f6fb/events.jsonl) |
| no-skill | new | 3 | True | True | 7833 | — | [Журнал](no-skill-new-3/runs/20261127-230256-e41ed9/events.jsonl) |
| no-skill | old | 1 | True | True | 8034 | — | [Журнал](no-skill-old-1/runs/20261127-230056-cb0473/events.jsonl) |
| no-skill | old | 2 | True | True | 7860 | — | [Журнал](no-skill-old-2/runs/20261127-230156-299d7d/events.jsonl) |
| no-skill | old | 3 | True | True | 9969 | — | [Журнал](no-skill-old-3/runs/20261127-230232-0dbf54/events.jsonl) |

## Разбор первой пары

Версия new: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "read_file": 8, "load_skill": 1, "bash": 2, "write_file": 1}; токены 24134. [События](bug-from-mcp-new-1/runs/20261127-225430-22d53f/events.jsonl).
Версия old: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "read_file": 4, "load_skill": 1, "bash": 2, "write_file": 1, "complete_task": 1}; токены 20747. [События](bug-from-mcp-old-1/runs/20261127-225347-38e9d3/events.jsonl).

## Вывод

new: 14 успешных из 15; ошибок выбора скилла 0; известных total tokens 179959.
old: 15 успешных из 15; ошибок выбора скилла 0; известных total tokens 162040.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
