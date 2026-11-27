# Результаты оценки

Сохранено попыток: 12. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | A | 3 | 3 | 24693 | 2810 | 3 |
| ambiguous-request | B | 3 | 3 | 28070 | 3432 | 2 |
| no-skill | A | 3 | 3 | 22174 | 1554 | 3 |
| no-skill | B | 3 | 3 | 27212 | 1031 | 3 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | A | 1 | True | n/a | 9764 | — | [Журнал](ambiguous-request-A-1/runs/20261127-224947-6303a3/events.jsonl) |
| ambiguous-request | A | 2 | True | n/a | 8397 | — | [Журнал](ambiguous-request-A-2/runs/20261127-225035-5c66ff/events.jsonl) |
| ambiguous-request | A | 3 | True | n/a | 9342 | — | [Журнал](ambiguous-request-A-3/runs/20261127-225152-aff834/events.jsonl) |
| ambiguous-request | B | 1 | True | True | 11127 | — | [Журнал](ambiguous-request-B-1/runs/20261127-225009-baaa70/events.jsonl) |
| ambiguous-request | B | 2 | True | True | 9078 | — | [Журнал](ambiguous-request-B-2/runs/20261127-225109-c69043/events.jsonl) |
| ambiguous-request | B | 3 | True | True | 11297 | — | [Журнал](ambiguous-request-B-3/runs/20261127-225232-907a2d/events.jsonl) |
| no-skill | A | 1 | True | n/a | 9127 | — | [Журнал](no-skill-A-1/runs/20261127-224743-f1e839/events.jsonl) |
| no-skill | A | 2 | True | n/a | 7660 | — | [Журнал](no-skill-A-2/runs/20261127-224826-84c72f/events.jsonl) |
| no-skill | A | 3 | True | n/a | 6941 | — | [Журнал](no-skill-A-3/runs/20261127-224855-1dc809/events.jsonl) |
| no-skill | B | 1 | True | True | 10056 | — | [Журнал](no-skill-B-1/runs/20261127-224808-4e01ab/events.jsonl) |
| no-skill | B | 2 | True | True | 8018 | — | [Журнал](no-skill-B-2/runs/20261127-224843-9a7488/events.jsonl) |
| no-skill | B | 3 | True | True | 10169 | — | [Журнал](no-skill-B-3/runs/20261127-224919-89b958/events.jsonl) |

## Разбор первой пары


## Вывод

A: 6 успешных из 6; ошибок выбора скилла 0; известных total tokens 51231.
B: 6 успешных из 6; ошибок выбора скилла 0; известных total tokens 59745.
На этом наборе суммарное число успешных попыток со скиллами не выше.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
