# Результаты оценки

Сохранено попыток: 30. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | new | 0 | 3 | 51803 | 4500 | 3 |
| ambiguous-request | old | 0 | 3 | 59651 | 4487 | 3 |
| bug-from-mcp | new | 3 | 3 | 44882 | 2752 | 3 |
| bug-from-mcp | old | 3 | 3 | 46534 | 2433 | 3 |
| dependencies-report | new | 2 | 3 | 40157 | 3195 | 2 |
| dependencies-report | old | 3 | 3 | 49415 | 3191 | 3 |
| mcp-failure | new | 3 | 3 | 9571 | 281 | 3 |
| mcp-failure | old | 3 | 3 | 9571 | 255 | 3 |
| no-skill | new | 0 | 3 | 69846 | 7588 | 3 |
| no-skill | old | 0 | 3 | 72254 | 7494 | 3 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | new | 1 | False | False | 15368 | — | [Журнал](ambiguous-request-new-1/runs/20261127-221802-a10cda/events.jsonl) |
| ambiguous-request | new | 2 | False | False | 15622 | — | [Журнал](ambiguous-request-new-2/runs/20261127-221913-53e5eb/events.jsonl) |
| ambiguous-request | new | 3 | False | False | 25313 | — | [Журнал](ambiguous-request-new-3/runs/20261127-222023-304822/events.jsonl) |
| ambiguous-request | old | 1 | False | False | 26273 | — | [Журнал](ambiguous-request-old-1/runs/20261127-221717-232b82/events.jsonl) |
| ambiguous-request | old | 2 | False | False | 18052 | — | [Журнал](ambiguous-request-old-2/runs/20261127-221833-07d928/events.jsonl) |
| ambiguous-request | old | 3 | False | False | 19813 | — | [Журнал](ambiguous-request-old-3/runs/20261127-221948-aa5adf/events.jsonl) |
| bug-from-mcp | new | 1 | True | True | 16143 | — | [Журнал](bug-from-mcp-new-1/runs/20261127-220542-5c74f0/events.jsonl) |
| bug-from-mcp | new | 2 | True | True | 15933 | — | [Журнал](bug-from-mcp-new-2/runs/20261127-220641-83e411/events.jsonl) |
| bug-from-mcp | new | 3 | True | True | 15558 | — | [Журнал](bug-from-mcp-new-3/runs/20261127-220742-e1867a/events.jsonl) |
| bug-from-mcp | old | 1 | True | True | 15665 | — | [Журнал](bug-from-mcp-old-1/runs/20261127-220517-5a146b/events.jsonl) |
| bug-from-mcp | old | 2 | True | True | 15323 | — | [Журнал](bug-from-mcp-old-2/runs/20261127-220617-238a55/events.jsonl) |
| bug-from-mcp | old | 3 | True | True | 17979 | — | [Журнал](bug-from-mcp-old-3/runs/20261127-220714-f2993f/events.jsonl) |
| dependencies-report | new | 1 | True | True | 12712 | — | [Журнал](dependencies-report-new-1/runs/20261127-220852-b2376d/events.jsonl) |
| dependencies-report | new | 2 | True | True | 12353 | — | [Журнал](dependencies-report-new-2/runs/20261127-220957-e0ccf3/events.jsonl) |
| dependencies-report | new | 3 | False | True | 18287 | Model request failed; see events | [Журнал](dependencies-report-new-3/runs/20261127-221052-271181/events.jsonl) |
| dependencies-report | old | 1 | True | True | 17273 | — | [Журнал](dependencies-report-old-1/runs/20261127-220818-237698/events.jsonl) |
| dependencies-report | old | 2 | True | True | 20061 | — | [Журнал](dependencies-report-old-2/runs/20261127-220923-9a9041/events.jsonl) |
| dependencies-report | old | 3 | True | True | 15272 | — | [Журнал](dependencies-report-old-3/runs/20261127-221023-f5852b/events.jsonl) |
| mcp-failure | new | 1 | True | True | 3278 | — | [Журнал](mcp-failure-new-1/runs/20261127-222127-f760b3/events.jsonl) |
| mcp-failure | new | 2 | True | True | 3295 | — | [Журнал](mcp-failure-new-2/runs/20261127-222145-1425d4/events.jsonl) |
| mcp-failure | new | 3 | True | True | 3279 | — | [Журнал](mcp-failure-new-3/runs/20261127-222202-ef4663/events.jsonl) |
| mcp-failure | old | 1 | True | True | 3284 | — | [Журнал](mcp-failure-old-1/runs/20261127-222115-434a2d/events.jsonl) |
| mcp-failure | old | 2 | True | True | 3283 | — | [Журнал](mcp-failure-old-2/runs/20261127-222135-a81fd8/events.jsonl) |
| mcp-failure | old | 3 | True | True | 3259 | — | [Журнал](mcp-failure-old-3/runs/20261127-222154-d7a3dd/events.jsonl) |
| no-skill | new | 1 | False | True | 26084 | model_requests limit reached | [Журнал](no-skill-new-1/runs/20261127-221225-4a885c/events.jsonl) |
| no-skill | new | 2 | False | True | 25428 | model_requests limit reached | [Журнал](no-skill-new-2/runs/20261127-221423-b68497/events.jsonl) |
| no-skill | new | 3 | False | True | 25922 | model_requests limit reached | [Журнал](no-skill-new-3/runs/20261127-221613-61c5fc/events.jsonl) |
| no-skill | old | 1 | False | True | 26543 | model_requests limit reached | [Журнал](no-skill-old-1/runs/20261127-221127-c957d2/events.jsonl) |
| no-skill | old | 2 | False | True | 27197 | model_requests limit reached | [Журнал](no-skill-old-2/runs/20261127-221321-aebe68/events.jsonl) |
| no-skill | old | 3 | False | True | 26008 | model_requests limit reached | [Журнал](no-skill-old-3/runs/20261127-221515-e6704c/events.jsonl) |

## Разбор первой пары

Версия new: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "load_skill": 1, "read_file": 4, "bash": 2, "write_file": 1}; токены 16143. [События](bug-from-mcp-new-1/runs/20261127-220542-5c74f0/events.jsonl).
Версия old: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "load_skill": 1, "read_file": 3, "bash": 2, "write_file": 1}; токены 15665. [События](bug-from-mcp-old-1/runs/20261127-220517-5a146b/events.jsonl).

## Вывод

new: 8 успешных из 15; ошибок выбора скилла 3; известных total tokens 234575.
old: 9 успешных из 15; ошибок выбора скилла 3; известных total tokens 255285.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
