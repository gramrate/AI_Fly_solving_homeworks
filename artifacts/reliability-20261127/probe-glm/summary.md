# Результаты оценки

Сохранено попыток: 6. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | A | 0 | 1 | 12090 | 1297 | 1 |
| ambiguous-request | B | 1 | 1 | 10223 | 1608 | 0 |
| bug-from-mcp | A | 1 | 1 | 12246 | 385 | 1 |
| bug-from-mcp | B | 1 | 1 | 20149 | 781 | 1 |
| no-skill | A | 1 | 1 | 9236 | 238 | 1 |
| no-skill | B | 1 | 1 | 7650 | 452 | 1 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | A | 1 | False | n/a | 13387 | — | [Журнал](ambiguous-request-A-1/runs/20261127-231016-c50bd3/events.jsonl) |
| ambiguous-request | B | 1 | True | False | 11831 | — | [Журнал](ambiguous-request-B-1/runs/20261127-231115-caf67e/events.jsonl) |
| bug-from-mcp | A | 1 | True | n/a | 12631 | — | [Журнал](bug-from-mcp-A-1/runs/20261127-230713-46043f/events.jsonl) |
| bug-from-mcp | B | 1 | True | True | 20930 | — | [Журнал](bug-from-mcp-B-1/runs/20261127-230759-eb6454/events.jsonl) |
| no-skill | A | 1 | True | n/a | 9474 | — | [Журнал](no-skill-A-1/runs/20261127-230907-805475/events.jsonl) |
| no-skill | B | 1 | True | True | 8102 | — | [Журнал](no-skill-B-1/runs/20261127-230941-5a8697/events.jsonl) |

## Разбор первой пары

Версия A: результат True; загрузки скиллов {}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "read_file": 2, "write_file": 1, "bash": 1}; токены 12631. [События](bug-from-mcp-A-1/runs/20261127-230713-46043f/events.jsonl).
Версия B: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "read_file": 2, "load_skill": 1, "bash": 2, "write_file": 1}; токены 20930. [События](bug-from-mcp-B-1/runs/20261127-230759-eb6454/events.jsonl).

## Вывод

A: 2 успешных из 3; ошибок выбора скилла 0; известных total tokens 35492.
B: 3 успешных из 3; ошибок выбора скилла 1; известных total tokens 40863.
На этом наборе суммарное число успешных попыток со скиллами выше.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
