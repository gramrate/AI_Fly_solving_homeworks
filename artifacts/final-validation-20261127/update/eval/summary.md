# Результаты оценки

Сохранено попыток: 30. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | new | 0 | 3 | 47124 | 3838 | 3 |
| ambiguous-request | old | 0 | 3 | 45054 | 3703 | 3 |
| bug-from-mcp | new | 3 | 3 | 47121 | 2787 | 3 |
| bug-from-mcp | old | 3 | 3 | 54087 | 2981 | 3 |
| dependencies-report | new | 3 | 3 | 39282 | 3870 | 3 |
| dependencies-report | old | 3 | 3 | 38758 | 3048 | 3 |
| mcp-failure | new | 3 | 3 | 16089 | 1411 | 3 |
| mcp-failure | old | 3 | 3 | 10950 | 910 | 3 |
| no-skill | new | 0 | 3 | 52239 | 5295 | 2 |
| no-skill | old | 0 | 3 | 71321 | 8646 | 3 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | new | 1 | False | False | 15013 | — | [Журнал](ambiguous-request-new-1/runs/20261127-215328-9032a9/events.jsonl) |
| ambiguous-request | new | 2 | False | False | 20145 | — | [Журнал](ambiguous-request-new-2/runs/20261127-215438-7f33d4/events.jsonl) |
| ambiguous-request | new | 3 | False | False | 15804 | — | [Журнал](ambiguous-request-new-3/runs/20261127-215552-c0fac3/events.jsonl) |
| ambiguous-request | old | 1 | False | False | 15070 | — | [Журнал](ambiguous-request-old-1/runs/20261127-215305-963f26/events.jsonl) |
| ambiguous-request | old | 2 | False | False | 15484 | — | [Журнал](ambiguous-request-old-2/runs/20261127-215407-a6c173/events.jsonl) |
| ambiguous-request | old | 3 | False | False | 18203 | — | [Журнал](ambiguous-request-old-3/runs/20261127-215518-469d13/events.jsonl) |
| bug-from-mcp | new | 1 | True | True | 15549 | — | [Журнал](bug-from-mcp-new-1/runs/20261127-214222-a6164e/events.jsonl) |
| bug-from-mcp | new | 2 | True | True | 15876 | — | [Журнал](bug-from-mcp-new-2/runs/20261127-214326-0b07f3/events.jsonl) |
| bug-from-mcp | new | 3 | True | True | 18483 | — | [Журнал](bug-from-mcp-new-3/runs/20261127-214435-ebd551/events.jsonl) |
| bug-from-mcp | old | 1 | True | True | 20436 | — | [Журнал](bug-from-mcp-old-1/runs/20261127-214141-fd6489/events.jsonl) |
| bug-from-mcp | old | 2 | True | True | 18318 | — | [Журнал](bug-from-mcp-old-2/runs/20261127-214251-094b72/events.jsonl) |
| bug-from-mcp | old | 3 | True | True | 18314 | — | [Журнал](bug-from-mcp-old-3/runs/20261127-214400-bb702d/events.jsonl) |
| dependencies-report | new | 1 | True | True | 15653 | — | [Журнал](dependencies-report-new-1/runs/20261127-214537-85d8f7/events.jsonl) |
| dependencies-report | new | 2 | True | True | 12628 | — | [Журнал](dependencies-report-new-2/runs/20261127-214644-8f780f/events.jsonl) |
| dependencies-report | new | 3 | True | True | 14871 | — | [Журнал](dependencies-report-new-3/runs/20261127-214743-c13a90/events.jsonl) |
| dependencies-report | old | 1 | True | True | 14705 | — | [Журнал](dependencies-report-old-1/runs/20261127-214512-31ba2f/events.jsonl) |
| dependencies-report | old | 2 | True | True | 12179 | — | [Журнал](dependencies-report-old-2/runs/20261127-214619-05f878/events.jsonl) |
| dependencies-report | old | 3 | True | True | 14922 | — | [Журнал](dependencies-report-old-3/runs/20261127-214715-13907a/events.jsonl) |
| mcp-failure | new | 1 | True | True | 3275 | — | [Журнал](mcp-failure-new-1/runs/20261127-215639-de15b5/events.jsonl) |
| mcp-failure | new | 2 | True | True | 7086 | — | [Журнал](mcp-failure-new-2/runs/20261127-215707-79bb0e/events.jsonl) |
| mcp-failure | new | 3 | True | True | 7139 | — | [Журнал](mcp-failure-new-3/runs/20261127-215738-06a78d/events.jsonl) |
| mcp-failure | old | 1 | True | True | 3351 | — | [Журнал](mcp-failure-old-1/runs/20261127-215631-3316dd/events.jsonl) |
| mcp-failure | old | 2 | True | True | 3294 | — | [Журнал](mcp-failure-old-2/runs/20261127-215652-818aad/events.jsonl) |
| mcp-failure | old | 3 | True | True | 5215 | — | [Журнал](mcp-failure-old-3/runs/20261127-215725-2d5fc8/events.jsonl) |
| no-skill | new | 1 | False | True | 26796 | model_requests limit reached | [Журнал](no-skill-new-1/runs/20261127-214917-b189c2/events.jsonl) |
| no-skill | new | 2 | False | True | 4840 | Model request failed; see events | [Журнал](no-skill-new-2/runs/20261127-215116-5adb4d/events.jsonl) |
| no-skill | new | 3 | False | True | 25898 | model_requests limit reached | [Журнал](no-skill-new-3/runs/20261127-215218-feb5e1/events.jsonl) |
| no-skill | old | 1 | False | True | 27593 | model_requests limit reached | [Журнал](no-skill-old-1/runs/20261127-214815-e3e7f8/events.jsonl) |
| no-skill | old | 2 | False | True | 26422 | model_requests limit reached | [Журнал](no-skill-old-2/runs/20261127-215014-3d6a27/events.jsonl) |
| no-skill | old | 3 | False | True | 25952 | model_requests limit reached | [Журнал](no-skill-old-3/runs/20261127-215126-959cd9/events.jsonl) |

## Разбор первой пары

Версия new: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"list_files": 1, "mcp_cards_get_card": 1, "read_file": 3, "load_skill": 1, "bash": 2, "write_file": 1}; токены 15549. [События](bug-from-mcp-new-1/runs/20261127-214222-a6164e/events.jsonl).
Версия old: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "load_skill": 1, "read_file": 4, "bash": 2, "write_file": 1}; токены 20436. [События](bug-from-mcp-old-1/runs/20261127-214141-fd6489/events.jsonl).

## Вывод

new: 9 успешных из 15; ошибок выбора скилла 3; известных total tokens 219056.
old: 9 успешных из 15; ошибок выбора скилла 3; известных total tokens 239458.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
