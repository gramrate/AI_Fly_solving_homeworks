# Результаты оценки

Сохранено попыток: 30. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | A | 3 | 3 | 20220 | 1411 | 3 |
| ambiguous-request | B | 3 | 3 | 18620 | 1201 | 3 |
| bug-from-mcp | A | 3 | 3 | 41963 | 1561 | 1 |
| bug-from-mcp | B | 2 | 3 | 43091 | 1370 | 1 |
| dependencies-report | A | 3 | 3 | 22176 | 891 | 2 |
| dependencies-report | B | 3 | 3 | 28501 | 1029 | 1 |
| mcp-failure | A | 3 | 3 | 9441 | 183 | 3 |
| mcp-failure | B | 3 | 3 | 10893 | 191 | 3 |
| no-skill | A | 3 | 3 | 19347 | 605 | 3 |
| no-skill | B | 3 | 3 | 22422 | 637 | 3 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | A | 1 | True | n/a | 7386 | — | [Журнал](ambiguous-request-A-1/runs/20261127-230609-8018e4/events.jsonl) |
| ambiguous-request | A | 2 | True | n/a | 7138 | — | [Журнал](ambiguous-request-A-2/runs/20261127-230644-b323cb/events.jsonl) |
| ambiguous-request | A | 3 | True | n/a | 7107 | — | [Журнал](ambiguous-request-A-3/runs/20261127-230722-21af21/events.jsonl) |
| ambiguous-request | B | 1 | True | True | 5917 | — | [Журнал](ambiguous-request-B-1/runs/20261127-230632-80e797/events.jsonl) |
| ambiguous-request | B | 2 | True | True | 7982 | — | [Журнал](ambiguous-request-B-2/runs/20261127-230701-4b318f/events.jsonl) |
| ambiguous-request | B | 3 | True | True | 5922 | — | [Журнал](ambiguous-request-B-3/runs/20261127-230736-71625c/events.jsonl) |
| bug-from-mcp | A | 1 | True | n/a | 16713 | — | [Журнал](bug-from-mcp-A-1/runs/20261127-225943-9f219d/events.jsonl) |
| bug-from-mcp | A | 2 | True | n/a | 14548 | — | [Журнал](bug-from-mcp-A-2/runs/20261127-230039-c73c50/events.jsonl) |
| bug-from-mcp | A | 3 | True | n/a | 12263 | — | [Журнал](bug-from-mcp-A-3/runs/20261127-230201-000d15/events.jsonl) |
| bug-from-mcp | B | 1 | False | False | 5958 | Model request failed; see events | [Журнал](bug-from-mcp-B-1/runs/20261127-230016-901cb4/events.jsonl) |
| bug-from-mcp | B | 2 | True | True | 22594 | — | [Журнал](bug-from-mcp-B-2/runs/20261127-230111-61dddf/events.jsonl) |
| bug-from-mcp | B | 3 | True | False | 15909 | — | [Журнал](bug-from-mcp-B-3/runs/20261127-230227-d83be2/events.jsonl) |
| dependencies-report | A | 1 | True | n/a | 7137 | — | [Журнал](dependencies-report-A-1/runs/20261127-230247-b48e71/events.jsonl) |
| dependencies-report | A | 2 | True | n/a | 8768 | — | [Журнал](dependencies-report-A-2/runs/20261127-230335-9856ba/events.jsonl) |
| dependencies-report | A | 3 | True | n/a | 7162 | — | [Журнал](dependencies-report-A-3/runs/20261127-230410-b224b1/events.jsonl) |
| dependencies-report | B | 1 | True | True | 10577 | — | [Журнал](dependencies-report-B-1/runs/20261127-230308-291e21/events.jsonl) |
| dependencies-report | B | 2 | True | True | 10580 | — | [Журнал](dependencies-report-B-2/runs/20261127-230351-7e59c0/events.jsonl) |
| dependencies-report | B | 3 | True | True | 8373 | — | [Журнал](dependencies-report-B-3/runs/20261127-230424-9f0606/events.jsonl) |
| mcp-failure | A | 1 | True | n/a | 3208 | — | [Журнал](mcp-failure-A-1/runs/20261127-230747-0869fd/events.jsonl) |
| mcp-failure | A | 2 | True | n/a | 3208 | — | [Журнал](mcp-failure-A-2/runs/20261127-230803-439f6f/events.jsonl) |
| mcp-failure | A | 3 | True | n/a | 3208 | — | [Журнал](mcp-failure-A-3/runs/20261127-230824-47e219/events.jsonl) |
| mcp-failure | B | 1 | True | True | 3688 | — | [Журнал](mcp-failure-B-1/runs/20261127-230754-55e5bd/events.jsonl) |
| mcp-failure | B | 2 | True | True | 3688 | — | [Журнал](mcp-failure-B-2/runs/20261127-230818-c8e69a/events.jsonl) |
| mcp-failure | B | 3 | True | True | 3708 | — | [Журнал](mcp-failure-B-3/runs/20261127-230832-258a45/events.jsonl) |
| no-skill | A | 1 | True | n/a | 6669 | — | [Журнал](no-skill-A-1/runs/20261127-230437-dcb33c/events.jsonl) |
| no-skill | A | 2 | True | n/a | 6638 | — | [Журнал](no-skill-A-2/runs/20261127-230507-6027ae/events.jsonl) |
| no-skill | A | 3 | True | n/a | 6645 | — | [Журнал](no-skill-A-3/runs/20261127-230541-7c5d6e/events.jsonl) |
| no-skill | B | 1 | True | True | 7613 | — | [Журнал](no-skill-B-1/runs/20261127-230454-347aae/events.jsonl) |
| no-skill | B | 2 | True | True | 7611 | — | [Журнал](no-skill-B-2/runs/20261127-230523-d8f2c7/events.jsonl) |
| no-skill | B | 3 | True | True | 7835 | — | [Журнал](no-skill-B-3/runs/20261127-230553-9871cc/events.jsonl) |

## Разбор первой пары

Версия A: результат True; загрузки скиллов {}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "read_file": 5, "write_file": 1, "bash": 1}; токены 16713. [События](bug-from-mcp-A-1/runs/20261127-225943-9f219d/events.jsonl).
Версия B: результат False; загрузки скиллов {}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "read_file": 3}; токены 5958. [События](bug-from-mcp-B-1/runs/20261127-230016-901cb4/events.jsonl).

## Вывод

A: 15 успешных из 15; ошибок выбора скилла 0; известных total tokens 117798.
B: 14 успешных из 15; ошибок выбора скилла 2; известных total tokens 127955.
На этом наборе суммарное число успешных попыток со скиллами не выше.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
