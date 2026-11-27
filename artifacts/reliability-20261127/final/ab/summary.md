# Результаты оценки

Сохранено попыток: 30. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | A | 3 | 3 | 26574 | 3838 | 2 |
| ambiguous-request | B | 3 | 3 | 28238 | 3227 | 1 |
| bug-from-mcp | A | 3 | 3 | 38390 | 2521 | 2 |
| bug-from-mcp | B | 2 | 3 | 55829 | 3103 | 1 |
| dependencies-report | A | 3 | 3 | 30962 | 1792 | 0 |
| dependencies-report | B | 3 | 3 | 31173 | 1581 | 1 |
| mcp-failure | A | 3 | 3 | 9828 | 248 | 3 |
| mcp-failure | B | 3 | 3 | 11294 | 253 | 3 |
| no-skill | A | 3 | 3 | 23709 | 1070 | 0 |
| no-skill | B | 3 | 3 | 25190 | 823 | 3 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | A | 1 | True | n/a | 10435 | — | [Журнал](ambiguous-request-A-1/runs/20261127-230240-0f4e68/events.jsonl) |
| ambiguous-request | A | 2 | True | n/a | 9651 | — | [Журнал](ambiguous-request-A-2/runs/20261127-230331-70735b/events.jsonl) |
| ambiguous-request | A | 3 | True | n/a | 10326 | — | [Журнал](ambiguous-request-A-3/runs/20261127-230430-6eddc8/events.jsonl) |
| ambiguous-request | B | 1 | True | True | 8858 | — | [Журнал](ambiguous-request-B-1/runs/20261127-230307-7e757f/events.jsonl) |
| ambiguous-request | B | 2 | True | True | 11307 | — | [Журнал](ambiguous-request-B-2/runs/20261127-230401-620f15/events.jsonl) |
| ambiguous-request | B | 3 | True | True | 11300 | — | [Журнал](ambiguous-request-B-3/runs/20261127-230456-a3637b/events.jsonl) |
| bug-from-mcp | A | 1 | True | n/a | 12628 | — | [Журнал](bug-from-mcp-A-1/runs/20261127-225346-9c3c45/events.jsonl) |
| bug-from-mcp | A | 2 | True | n/a | 15420 | — | [Журнал](bug-from-mcp-A-2/runs/20261127-225529-5fb2ae/events.jsonl) |
| bug-from-mcp | A | 3 | True | n/a | 12863 | — | [Журнал](bug-from-mcp-A-3/runs/20261127-225646-29def8/events.jsonl) |
| bug-from-mcp | B | 1 | True | True | 17601 | — | [Журнал](bug-from-mcp-B-1/runs/20261127-225422-a0b351/events.jsonl) |
| bug-from-mcp | B | 2 | False | True | 17600 | model_requests limit reached | [Журнал](bug-from-mcp-B-2/runs/20261127-225600-553089/events.jsonl) |
| bug-from-mcp | B | 3 | True | True | 23731 | — | [Журнал](bug-from-mcp-B-3/runs/20261127-225716-669d44/events.jsonl) |
| dependencies-report | A | 1 | True | n/a | 9156 | — | [Журнал](dependencies-report-A-1/runs/20261127-225749-e86374/events.jsonl) |
| dependencies-report | A | 2 | True | n/a | 7315 | — | [Журнал](dependencies-report-A-2/runs/20261127-225834-b78024/events.jsonl) |
| dependencies-report | A | 3 | True | n/a | 16283 | — | [Журнал](dependencies-report-A-3/runs/20261127-225909-8a8e19/events.jsonl) |
| dependencies-report | B | 1 | True | True | 10798 | — | [Журнал](dependencies-report-B-1/runs/20261127-225808-4ed478/events.jsonl) |
| dependencies-report | B | 2 | True | True | 11069 | — | [Журнал](dependencies-report-B-2/runs/20261127-225850-81d22f/events.jsonl) |
| dependencies-report | B | 3 | True | True | 10887 | — | [Журнал](dependencies-report-B-3/runs/20261127-225946-9533cc/events.jsonl) |
| mcp-failure | A | 1 | True | n/a | 3365 | — | [Журнал](mcp-failure-A-1/runs/20261127-230523-be3700/events.jsonl) |
| mcp-failure | A | 2 | True | n/a | 3362 | — | [Журнал](mcp-failure-A-2/runs/20261127-230545-0bd507/events.jsonl) |
| mcp-failure | A | 3 | True | n/a | 3349 | — | [Журнал](mcp-failure-A-3/runs/20261127-230604-b25349/events.jsonl) |
| mcp-failure | B | 1 | True | True | 3825 | — | [Журнал](mcp-failure-B-1/runs/20261127-230536-616a16/events.jsonl) |
| mcp-failure | B | 2 | True | True | 3858 | — | [Журнал](mcp-failure-B-2/runs/20261127-230552-8ef6b9/events.jsonl) |
| mcp-failure | B | 3 | True | True | 3864 | — | [Журнал](mcp-failure-B-3/runs/20261127-230616-8b827e/events.jsonl) |
| no-skill | A | 1 | True | n/a | 8909 | — | [Журнал](no-skill-A-1/runs/20261127-230009-2d2634/events.jsonl) |
| no-skill | A | 2 | True | n/a | 8754 | — | [Журнал](no-skill-A-2/runs/20261127-230056-30ff00/events.jsonl) |
| no-skill | A | 3 | True | n/a | 7116 | — | [Журнал](no-skill-A-3/runs/20261127-230152-d2053b/events.jsonl) |
| no-skill | B | 1 | True | True | 7981 | — | [Журнал](no-skill-B-1/runs/20261127-230040-31b885/events.jsonl) |
| no-skill | B | 2 | True | True | 10036 | — | [Журнал](no-skill-B-2/runs/20261127-230116-b2b7f2/events.jsonl) |
| no-skill | B | 3 | True | True | 7996 | — | [Журнал](no-skill-B-3/runs/20261127-230225-8fe476/events.jsonl) |

## Разбор первой пары

Версия A: результат True; загрузки скиллов {}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "read_file": 4, "write_file": 1, "bash": 1}; токены 12628. [События](bug-from-mcp-A-1/runs/20261127-225346-9c3c45/events.jsonl).
Версия B: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "read_file": 4, "load_skill": 1, "bash": 2, "write_file": 1}; токены 17601. [События](bug-from-mcp-B-1/runs/20261127-225422-a0b351/events.jsonl).

## Вывод

A: 15 успешных из 15; ошибок выбора скилла 0; известных total tokens 138932.
B: 14 успешных из 15; ошибок выбора скилла 0; известных total tokens 160711.
На этом наборе суммарное число успешных попыток со скиллами не выше.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
