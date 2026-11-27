# Результаты оценки

Сохранено попыток: 30. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | A | 0 | 3 | 49782 | 5898 | 3 |
| ambiguous-request | B | 0 | 3 | 50892 | 5681 | 2 |
| bug-from-mcp | A | 3 | 3 | 36018 | 2476 | 3 |
| bug-from-mcp | B | 3 | 3 | 54292 | 3511 | 3 |
| dependencies-report | A | 2 | 3 | 39782 | 2990 | 2 |
| dependencies-report | B | 3 | 3 | 47741 | 3209 | 3 |
| mcp-failure | A | 3 | 3 | 8395 | 236 | 3 |
| mcp-failure | B | 3 | 3 | 9859 | 238 | 3 |
| no-skill | A | 0 | 3 | 54723 | 6280 | 3 |
| no-skill | B | 0 | 3 | 70854 | 6958 | 3 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | A | 1 | False | n/a | 16661 | — | [Журнал](ambiguous-request-A-1/runs/20261127-221721-e1bf0b/events.jsonl) |
| ambiguous-request | A | 2 | False | n/a | 23581 | — | [Журнал](ambiguous-request-A-2/runs/20261127-221844-fb8298/events.jsonl) |
| ambiguous-request | A | 3 | False | n/a | 15438 | — | [Журнал](ambiguous-request-A-3/runs/20261127-222028-01a0d5/events.jsonl) |
| ambiguous-request | B | 1 | False | False | 25374 | — | [Журнал](ambiguous-request-B-1/runs/20261127-221756-abea36/events.jsonl) |
| ambiguous-request | B | 2 | False | False | 19410 | — | [Журнал](ambiguous-request-B-2/runs/20261127-221948-b768c5/events.jsonl) |
| ambiguous-request | B | 3 | False | False | 11789 | Model request failed; see events | [Журнал](ambiguous-request-B-3/runs/20261127-222102-2efc55/events.jsonl) |
| bug-from-mcp | A | 1 | True | n/a | 13566 | — | [Журнал](bug-from-mcp-A-1/runs/20261127-220517-6957da/events.jsonl) |
| bug-from-mcp | A | 2 | True | n/a | 15885 | — | [Журнал](bug-from-mcp-A-2/runs/20261127-220623-857777/events.jsonl) |
| bug-from-mcp | A | 3 | True | n/a | 9043 | — | [Журнал](bug-from-mcp-A-3/runs/20261127-220740-6fc74a/events.jsonl) |
| bug-from-mcp | B | 1 | True | True | 16322 | — | [Журнал](bug-from-mcp-B-1/runs/20261127-220544-856e53/events.jsonl) |
| bug-from-mcp | B | 2 | True | True | 24720 | — | [Журнал](bug-from-mcp-B-2/runs/20261127-220654-b68092/events.jsonl) |
| bug-from-mcp | B | 3 | True | True | 16761 | — | [Журнал](bug-from-mcp-B-3/runs/20261127-220803-7f5428/events.jsonl) |
| dependencies-report | A | 1 | True | n/a | 17533 | — | [Журнал](dependencies-report-A-1/runs/20261127-220837-31c312/events.jsonl) |
| dependencies-report | A | 2 | True | n/a | 22474 | — | [Журнал](dependencies-report-A-2/runs/20261127-220954-d911e7/events.jsonl) |
| dependencies-report | A | 3 | False | n/a | 2765 | Model request failed; see events | [Журнал](dependencies-report-A-3/runs/20261127-221113-3483fe/events.jsonl) |
| dependencies-report | B | 1 | True | True | 15230 | — | [Журнал](dependencies-report-B-1/runs/20261127-220922-ba6d81/events.jsonl) |
| dependencies-report | B | 2 | True | True | 18046 | — | [Журнал](dependencies-report-B-2/runs/20261127-221039-34574b/events.jsonl) |
| dependencies-report | B | 3 | True | True | 17674 | — | [Журнал](dependencies-report-B-3/runs/20261127-221127-0e4b43/events.jsonl) |
| mcp-failure | A | 1 | True | n/a | 2861 | — | [Журнал](mcp-failure-A-1/runs/20261127-222127-dea074/events.jsonl) |
| mcp-failure | A | 2 | True | n/a | 2873 | — | [Журнал](mcp-failure-A-2/runs/20261127-222144-72c287/events.jsonl) |
| mcp-failure | A | 3 | True | n/a | 2897 | — | [Журнал](mcp-failure-A-3/runs/20261127-222201-7e95b4/events.jsonl) |
| mcp-failure | B | 1 | True | True | 3358 | — | [Журнал](mcp-failure-B-1/runs/20261127-222136-97569d/events.jsonl) |
| mcp-failure | B | 2 | True | True | 3381 | — | [Журнал](mcp-failure-B-2/runs/20261127-222152-a6d5cd/events.jsonl) |
| mcp-failure | B | 3 | True | True | 3358 | — | [Журнал](mcp-failure-B-3/runs/20261127-222217-68379e/events.jsonl) |
| no-skill | A | 1 | False | n/a | 23315 | model_requests limit reached | [Журнал](no-skill-A-1/runs/20261127-221156-f63b7f/events.jsonl) |
| no-skill | A | 2 | False | n/a | 13749 | — | [Журнал](no-skill-A-2/runs/20261127-221336-eea93b/events.jsonl) |
| no-skill | A | 3 | False | n/a | 23939 | model_requests limit reached | [Журнал](no-skill-A-3/runs/20261127-221522-e49cb7/events.jsonl) |
| no-skill | B | 1 | False | True | 24315 | — | [Журнал](no-skill-B-1/runs/20261127-221250-90b56e/events.jsonl) |
| no-skill | B | 2 | False | True | 27059 | model_requests limit reached | [Журнал](no-skill-B-2/runs/20261127-221422-ce7214/events.jsonl) |
| no-skill | B | 3 | False | True | 26438 | model_requests limit reached | [Журнал](no-skill-B-3/runs/20261127-221619-7099b2/events.jsonl) |

## Разбор первой пары

Версия A: результат True; загрузки скиллов {}; вызовы {"list_files": 1, "mcp_cards_get_card": 1, "read_file": 6, "write_file": 1, "bash": 1}; токены 13566. [События](bug-from-mcp-A-1/runs/20261127-220517-6957da/events.jsonl).
Версия B: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"list_files": 1, "mcp_cards_get_card": 1, "read_file": 4, "load_skill": 1, "bash": 2, "write_file": 1}; токены 16322. [События](bug-from-mcp-B-1/runs/20261127-220544-856e53/events.jsonl).

## Вывод

A: 8 успешных из 15; ошибок выбора скилла 0; известных total tokens 206580.
B: 9 успешных из 15; ошибок выбора скилла 3; известных total tokens 253235.
На этом наборе суммарное число успешных попыток со скиллами выше.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
