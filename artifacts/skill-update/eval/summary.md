# Результаты оценки

Сохранено попыток: 30. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | new | 0 | 3 | 39520 | 3320 | 3 |
| ambiguous-request | old | 0 | 3 | 45729 | 3657 | 3 |
| bug-from-mcp | new | 3 | 3 | 60941 | 3702 | 3 |
| bug-from-mcp | old | 2 | 3 | 46710 | 2513 | 3 |
| dependencies-report | new | 3 | 3 | 49925 | 4457 | 3 |
| dependencies-report | old | 3 | 3 | 35974 | 2930 | 3 |
| mcp-failure | new | 3 | 3 | 9179 | 805 | 3 |
| mcp-failure | old | 3 | 3 | 17534 | 1655 | 3 |
| no-skill | new | 0 | 3 | 59127 | 7463 | 2 |
| no-skill | old | 0 | 3 | 51751 | 6443 | 3 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | new | 1 | False | False | 15638 | — | [Журнал](ambiguous-request-new-1/runs/20261127-195529-b93703/events.jsonl) |
| ambiguous-request | new | 2 | False | False | 14993 | — | [Журнал](ambiguous-request-new-2/runs/20261127-195636-cc1176/events.jsonl) |
| ambiguous-request | new | 3 | False | False | 12209 | — | [Журнал](ambiguous-request-new-3/runs/20261127-195739-c8177f/events.jsonl) |
| ambiguous-request | old | 1 | False | False | 15317 | — | [Журнал](ambiguous-request-old-1/runs/20261127-195459-afe6bf/events.jsonl) |
| ambiguous-request | old | 2 | False | False | 19086 | — | [Журнал](ambiguous-request-old-2/runs/20261127-195558-325527/events.jsonl) |
| ambiguous-request | old | 3 | False | False | 14983 | — | [Журнал](ambiguous-request-old-3/runs/20261127-195705-7424ed/events.jsonl) |
| bug-from-mcp | new | 1 | True | True | 18012 | — | [Журнал](bug-from-mcp-new-1/runs/20261127-194310-e04dd9/events.jsonl) |
| bug-from-mcp | new | 2 | True | True | 21341 | — | [Журнал](bug-from-mcp-new-2/runs/20261127-194421-a7f5d9/events.jsonl) |
| bug-from-mcp | new | 3 | True | True | 25290 | — | [Журнал](bug-from-mcp-new-3/runs/20261127-194521-df4e04/events.jsonl) |
| bug-from-mcp | old | 1 | False | True | 18658 | — | [Журнал](bug-from-mcp-old-1/runs/20261127-194233-84a7f4/events.jsonl) |
| bug-from-mcp | old | 2 | True | True | 15300 | — | [Журнал](bug-from-mcp-old-2/runs/20261127-194350-d9a270/events.jsonl) |
| bug-from-mcp | old | 3 | True | True | 15265 | — | [Журнал](bug-from-mcp-old-3/runs/20261127-194458-7957e7/events.jsonl) |
| dependencies-report | new | 1 | True | True | 19548 | — | [Журнал](dependencies-report-new-1/runs/20261127-194641-65338c/events.jsonl) |
| dependencies-report | new | 2 | True | True | 20117 | — | [Журнал](dependencies-report-new-2/runs/20261127-194733-c81ea3/events.jsonl) |
| dependencies-report | new | 3 | True | True | 14717 | — | [Журнал](dependencies-report-new-3/runs/20261127-194854-ec67b1/events.jsonl) |
| dependencies-report | old | 1 | True | True | 14571 | — | [Журнал](dependencies-report-old-1/runs/20261127-194609-5070a4/events.jsonl) |
| dependencies-report | old | 2 | True | True | 9682 | — | [Журнал](dependencies-report-old-2/runs/20261127-194717-d9f3d1/events.jsonl) |
| dependencies-report | old | 3 | True | True | 14651 | — | [Журнал](dependencies-report-old-3/runs/20261127-194819-b69c58/events.jsonl) |
| mcp-failure | new | 1 | True | True | 3389 | — | [Журнал](mcp-failure-new-1/runs/20261127-195822-539db0/events.jsonl) |
| mcp-failure | new | 2 | True | True | 3185 | — | [Журнал](mcp-failure-new-2/runs/20261127-195857-21eb50/events.jsonl) |
| mcp-failure | new | 3 | True | True | 3410 | — | [Журнал](mcp-failure-new-3/runs/20261127-195930-0b9af9/events.jsonl) |
| mcp-failure | old | 1 | True | True | 5210 | — | [Журнал](mcp-failure-old-1/runs/20261127-195807-60b6f6/events.jsonl) |
| mcp-failure | old | 2 | True | True | 6954 | — | [Журнал](mcp-failure-old-2/runs/20261127-195835-765ae5/events.jsonl) |
| mcp-failure | old | 3 | True | True | 7025 | — | [Журнал](mcp-failure-old-3/runs/20261127-195907-d4de95/events.jsonl) |
| no-skill | new | 1 | False | True | 12943 | RemoteDisconnected | [Журнал](no-skill-new-1/runs/20261127-194957-dd68d4/events.jsonl) |
| no-skill | new | 2 | False | True | 27614 | model_requests limit reached | [Журнал](no-skill-new-2/runs/20261127-195202-96044d/events.jsonl) |
| no-skill | new | 3 | False | True | 26033 | model_requests limit reached | [Журнал](no-skill-new-3/runs/20261127-195359-9fb24a/events.jsonl) |
| no-skill | old | 1 | False | True | 15382 | — | [Журнал](no-skill-old-1/runs/20261127-194922-33f592/events.jsonl) |
| no-skill | old | 2 | False | True | 16953 | — | [Журнал](no-skill-old-2/runs/20261127-195120-a03648/events.jsonl) |
| no-skill | old | 3 | False | True | 25859 | model_requests limit reached | [Журнал](no-skill-old-3/runs/20261127-195302-2ff2c8/events.jsonl) |

## Разбор первой пары

Версия new: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"list_files": 1, "mcp_cards_get_card": 1, "load_skill": 1, "read_file": 5, "bash": 2, "write_file": 1}; токены 18012. [События](bug-from-mcp-new-1/runs/20261127-194310-e04dd9/events.jsonl).
Версия old: результат False; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"load_skill": 1, "mcp_cards_get_card": 1, "list_files": 1, "read_file": 4, "write_file": 2, "bash": 2, "delete_file": 1}; токены 18658. [События](bug-from-mcp-old-1/runs/20261127-194233-84a7f4/events.jsonl).

## Вывод

new: 9 успешных из 15; ошибок выбора скилла 3; известных total tokens 238439.
old: 8 успешных из 15; ошибок выбора скилла 3; известных total tokens 214896.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
