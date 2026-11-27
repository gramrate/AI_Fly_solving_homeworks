# Результаты оценки

Сохранено попыток: 30. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | A | 0 | 3 | 52524 | 4842 | 3 |
| ambiguous-request | B | 0 | 3 | 44669 | 3228 | 3 |
| bug-from-mcp | A | 2 | 3 | 38988 | 2675 | 3 |
| bug-from-mcp | B | 3 | 3 | 60145 | 3128 | 3 |
| dependencies-report | A | 0 | 3 | 64978 | 6077 | 3 |
| dependencies-report | B | 3 | 3 | 50717 | 4329 | 3 |
| mcp-failure | A | 2 | 3 | 14180 | 1129 | 3 |
| mcp-failure | B | 3 | 3 | 13215 | 1338 | 3 |
| no-skill | A | 0 | 3 | 64010 | 9048 | 3 |
| no-skill | B | 0 | 3 | 61044 | 7858 | 2 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | A | 1 | False | n/a | 25965 | — | [Журнал](ambiguous-request-A-1/runs/20261127-215509-07fd16/events.jsonl) |
| ambiguous-request | A | 2 | False | n/a | 14022 | — | [Журнал](ambiguous-request-A-2/runs/20261127-215636-fe0b8c/events.jsonl) |
| ambiguous-request | A | 3 | False | n/a | 17379 | — | [Журнал](ambiguous-request-A-3/runs/20261127-215751-a6cb7e/events.jsonl) |
| ambiguous-request | B | 1 | False | False | 15232 | — | [Журнал](ambiguous-request-B-1/runs/20261127-215604-96dace/events.jsonl) |
| ambiguous-request | B | 2 | False | False | 18930 | — | [Журнал](ambiguous-request-B-2/runs/20261127-215715-407cb3/events.jsonl) |
| ambiguous-request | B | 3 | False | False | 13735 | — | [Журнал](ambiguous-request-B-3/runs/20261127-215829-7f95f7/events.jsonl) |
| bug-from-mcp | A | 1 | False | n/a | 18983 | — | [Журнал](bug-from-mcp-A-1/runs/20261127-214141-968df8/events.jsonl) |
| bug-from-mcp | A | 2 | True | n/a | 9192 | — | [Журнал](bug-from-mcp-A-2/runs/20261127-214317-4f0d13/events.jsonl) |
| bug-from-mcp | A | 3 | True | n/a | 13488 | — | [Журнал](bug-from-mcp-A-3/runs/20261127-214408-8fe2e8/events.jsonl) |
| bug-from-mcp | B | 1 | True | True | 29959 | — | [Журнал](bug-from-mcp-B-1/runs/20261127-214226-f772fd/events.jsonl) |
| bug-from-mcp | B | 2 | True | True | 13861 | — | [Журнал](bug-from-mcp-B-2/runs/20261127-214339-5d97b3/events.jsonl) |
| bug-from-mcp | B | 3 | True | True | 19453 | — | [Журнал](bug-from-mcp-B-3/runs/20261127-214438-ef352e/events.jsonl) |
| dependencies-report | A | 1 | False | n/a | 19174 | — | [Журнал](dependencies-report-A-1/runs/20261127-214515-d46617/events.jsonl) |
| dependencies-report | A | 2 | False | n/a | 25462 | — | [Журнал](dependencies-report-A-2/runs/20261127-214629-094c63/events.jsonl) |
| dependencies-report | A | 3 | False | n/a | 26419 | — | [Журнал](dependencies-report-A-3/runs/20261127-214808-2fa71b/events.jsonl) |
| dependencies-report | B | 1 | True | True | 15424 | — | [Журнал](dependencies-report-B-1/runs/20261127-214555-7beeeb/events.jsonl) |
| dependencies-report | B | 2 | True | True | 15405 | — | [Журнал](dependencies-report-B-2/runs/20261127-214734-226a52/events.jsonl) |
| dependencies-report | B | 3 | True | True | 24217 | — | [Журнал](dependencies-report-B-3/runs/20261127-214908-4a5bbb/events.jsonl) |
| mcp-failure | A | 1 | False | n/a | 4421 | — | [Журнал](mcp-failure-A-1/runs/20261127-215907-b5eb09/events.jsonl) |
| mcp-failure | A | 2 | True | n/a | 6171 | — | [Журнал](mcp-failure-A-2/runs/20261127-215938-07fdd3/events.jsonl) |
| mcp-failure | A | 3 | True | n/a | 4717 | — | [Журнал](mcp-failure-A-3/runs/20261127-220007-231b37/events.jsonl) |
| mcp-failure | B | 1 | True | True | 5792 | — | [Журнал](mcp-failure-B-1/runs/20261127-215920-0ab181/events.jsonl) |
| mcp-failure | B | 2 | True | True | 3482 | — | [Журнал](mcp-failure-B-2/runs/20261127-215953-5daee9/events.jsonl) |
| mcp-failure | B | 3 | True | True | 5279 | — | [Журнал](mcp-failure-B-3/runs/20261127-220021-cb7ebd/events.jsonl) |
| no-skill | A | 1 | False | n/a | 24254 | model_requests limit reached | [Журнал](no-skill-A-1/runs/20261127-214950-091899/events.jsonl) |
| no-skill | A | 2 | False | n/a | 25369 | model_requests limit reached | [Журнал](no-skill-A-2/runs/20261127-215126-4776aa/events.jsonl) |
| no-skill | A | 3 | False | n/a | 23435 | model_requests limit reached | [Журнал](no-skill-A-3/runs/20261127-215317-9c05d7/events.jsonl) |
| no-skill | B | 1 | False | True | 14502 | Model request failed; see events | [Журнал](no-skill-B-1/runs/20261127-215044-a2b19f/events.jsonl) |
| no-skill | B | 2 | False | True | 26941 | model_requests limit reached | [Журнал](no-skill-B-2/runs/20261127-215226-3947cc/events.jsonl) |
| no-skill | B | 3 | False | True | 27459 | model_requests limit reached | [Журнал](no-skill-B-3/runs/20261127-215412-a6e723/events.jsonl) |

## Разбор первой пары

Версия A: результат False; загрузки скиллов {}; вызовы {"list_files": 1, "mcp_cards_get_card": 1, "read_file": 5, "write_file": 2, "bash": 2, "delete_file": 1}; токены 18983. [События](bug-from-mcp-A-1/runs/20261127-214141-968df8/events.jsonl).
Версия B: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"list_files": 1, "mcp_cards_get_card": 1, "load_skill": 1, "read_file": 8, "bash": 2, "write_file": 1}; токены 29959. [События](bug-from-mcp-B-1/runs/20261127-214226-f772fd/events.jsonl).

## Вывод

A: 4 успешных из 15; ошибок выбора скилла 0; известных total tokens 258451.
B: 9 успешных из 15; ошибок выбора скилла 3; известных total tokens 249671.
На этом наборе суммарное число успешных попыток со скиллами выше.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
