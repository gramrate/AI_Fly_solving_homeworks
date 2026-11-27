# Результаты оценки

Сохранено попыток: 30. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | new | 3 | 3 | 22162 | 1394 | 3 |
| ambiguous-request | old | 3 | 3 | 19967 | 1241 | 3 |
| bug-from-mcp | new | 2 | 3 | 58038 | 1961 | 0 |
| bug-from-mcp | old | 2 | 3 | 55114 | 1684 | 0 |
| dependencies-report | new | 3 | 3 | 34310 | 1271 | 2 |
| dependencies-report | old | 3 | 3 | 27472 | 931 | 2 |
| mcp-failure | new | 3 | 3 | 10596 | 188 | 3 |
| mcp-failure | old | 3 | 3 | 10609 | 197 | 3 |
| no-skill | new | 3 | 3 | 21741 | 585 | 3 |
| no-skill | old | 3 | 3 | 21600 | 626 | 3 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | new | 1 | True | True | 9842 | — | [Журнал](ambiguous-request-new-1/runs/20261127-230734-e6eef5/events.jsonl) |
| ambiguous-request | new | 2 | True | True | 7773 | — | [Журнал](ambiguous-request-new-2/runs/20261127-230805-20a511/events.jsonl) |
| ambiguous-request | new | 3 | True | True | 5941 | — | [Журнал](ambiguous-request-new-3/runs/20261127-230836-7679dd/events.jsonl) |
| ambiguous-request | old | 1 | True | True | 7777 | — | [Журнал](ambiguous-request-old-1/runs/20261127-230719-ce487c/events.jsonl) |
| ambiguous-request | old | 2 | True | True | 7610 | — | [Журнал](ambiguous-request-old-2/runs/20261127-230752-076e00/events.jsonl) |
| ambiguous-request | old | 3 | True | True | 5821 | — | [Журнал](ambiguous-request-old-3/runs/20261127-230825-9489b2/events.jsonl) |
| bug-from-mcp | new | 1 | True | True | 25675 | — | [Журнал](bug-from-mcp-new-1/runs/20261127-230034-0289ed/events.jsonl) |
| bug-from-mcp | new | 2 | True | False | 15629 | — | [Журнал](bug-from-mcp-new-2/runs/20261127-230156-7229b7/events.jsonl) |
| bug-from-mcp | new | 3 | False | True | 18695 | model_requests limit reached | [Журнал](bug-from-mcp-new-3/runs/20261127-230305-991f03/events.jsonl) |
| bug-from-mcp | old | 1 | False | True | 21410 | model_requests limit reached | [Журнал](bug-from-mcp-old-1/runs/20261127-225944-6e4da4/events.jsonl) |
| bug-from-mcp | old | 2 | True | False | 13302 | — | [Журнал](bug-from-mcp-old-2/runs/20261127-230116-692625/events.jsonl) |
| bug-from-mcp | old | 3 | True | True | 22086 | — | [Журнал](bug-from-mcp-old-3/runs/20261127-230226-dec906/events.jsonl) |
| dependencies-report | new | 1 | True | True | 12259 | — | [Журнал](dependencies-report-new-1/runs/20261127-230407-09ae8a/events.jsonl) |
| dependencies-report | new | 2 | True | True | 12764 | — | [Журнал](dependencies-report-new-2/runs/20261127-230451-69586e/events.jsonl) |
| dependencies-report | new | 3 | True | True | 10558 | — | [Журнал](dependencies-report-new-3/runs/20261127-230529-6e7e75/events.jsonl) |
| dependencies-report | old | 1 | True | True | 9913 | — | [Журнал](dependencies-report-old-1/runs/20261127-230346-a7034c/events.jsonl) |
| dependencies-report | old | 2 | True | True | 10288 | — | [Журнал](dependencies-report-old-2/runs/20261127-230432-d66804/events.jsonl) |
| dependencies-report | old | 3 | True | True | 8202 | — | [Журнал](dependencies-report-old-3/runs/20261127-230511-c77f97/events.jsonl) |
| mcp-failure | new | 1 | True | True | 3604 | — | [Журнал](mcp-failure-new-1/runs/20261127-230856-fd70d1/events.jsonl) |
| mcp-failure | new | 2 | True | True | 3590 | — | [Журнал](mcp-failure-new-2/runs/20261127-230912-7080cb/events.jsonl) |
| mcp-failure | new | 3 | True | True | 3590 | — | [Журнал](mcp-failure-new-3/runs/20261127-230930-300cda/events.jsonl) |
| mcp-failure | old | 1 | True | True | 3610 | — | [Журнал](mcp-failure-old-1/runs/20261127-230849-ff7e80/events.jsonl) |
| mcp-failure | old | 2 | True | True | 3606 | — | [Журнал](mcp-failure-old-2/runs/20261127-230903-5baf24/events.jsonl) |
| mcp-failure | old | 3 | True | True | 3590 | — | [Журнал](mcp-failure-old-3/runs/20261127-230922-1e6033/events.jsonl) |
| no-skill | new | 1 | True | True | 7632 | — | [Журнал](no-skill-new-1/runs/20261127-230603-ce157c/events.jsonl) |
| no-skill | new | 2 | True | True | 7349 | — | [Журнал](no-skill-new-2/runs/20261127-230634-a3834d/events.jsonl) |
| no-skill | new | 3 | True | True | 7345 | — | [Журнал](no-skill-new-3/runs/20261127-230703-18ef13/events.jsonl) |
| no-skill | old | 1 | True | True | 7354 | — | [Журнал](no-skill-old-1/runs/20261127-230547-bcd715/events.jsonl) |
| no-skill | old | 2 | True | True | 7436 | — | [Журнал](no-skill-old-2/runs/20261127-230619-28de11/events.jsonl) |
| no-skill | old | 3 | True | True | 7436 | — | [Журнал](no-skill-old-3/runs/20261127-230647-843fac/events.jsonl) |

## Разбор первой пары

Версия new: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "read_file": 4, "load_skill": 1, "bash": 4, "write_file": 1}; токены 25675. [События](bug-from-mcp-new-1/runs/20261127-230034-0289ed/events.jsonl).
Версия old: результат False; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"mcp_cards_get_card": 1, "list_files": 1, "read_file": 5, "load_skill": 1, "bash": 2, "write_file": 1}; токены 21410. [События](bug-from-mcp-old-1/runs/20261127-225944-6e4da4/events.jsonl).

## Вывод

new: 14 успешных из 15; ошибок выбора скилла 1; известных total tokens 152246.
old: 14 успешных из 15; ошибок выбора скилла 1; известных total tokens 139441.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
