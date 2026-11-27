# Результаты оценки

Сохранено попыток: 30. Неудачные попытки включены.

| Сценарий | Версия | Успешно | Попыток | Input | Output | Полный usage |
|---|---|---:|---:|---:|---:|---:|
| ambiguous-request | A | 0 | 3 | 46711 | 6971 | 3 |
| ambiguous-request | B | 0 | 3 | 51066 | 3512 | 3 |
| bug-from-mcp | A | 3 | 3 | 38308 | 2755 | 3 |
| bug-from-mcp | B | 2 | 3 | 61158 | 4041 | 2 |
| dependencies-report | A | 1 | 3 | 52751 | 3711 | 3 |
| dependencies-report | B | 3 | 3 | 47935 | 3676 | 3 |
| mcp-failure | A | 3 | 3 | 9745 | 841 | 3 |
| mcp-failure | B | 3 | 3 | 16632 | 1277 | 3 |
| no-skill | A | 0 | 3 | 54045 | 5706 | 2 |
| no-skill | B | 0 | 3 | 58887 | 7513 | 3 |

Числа токенов — известная часть API usage; неполные данные не считаются нулевым расходом.

## Все попытки

| Сценарий | Версия | Trial | Результат | Выбор скилла | Токены | Ошибка | События |
|---|---|---:|---|---|---:|---|---|
| ambiguous-request | A | 1 | False | n/a | 19332 | — | [Журнал](ambiguous-request-A-1/runs/20261127-195228-b60a13/events.jsonl) |
| ambiguous-request | A | 2 | False | n/a | 15708 | — | [Журнал](ambiguous-request-A-2/runs/20261127-195347-6fe699/events.jsonl) |
| ambiguous-request | A | 3 | False | n/a | 18642 | — | [Журнал](ambiguous-request-A-3/runs/20261127-195520-fbab4a/events.jsonl) |
| ambiguous-request | B | 1 | False | False | 16941 | — | [Журнал](ambiguous-request-B-1/runs/20261127-195313-aa32a0/events.jsonl) |
| ambiguous-request | B | 2 | False | True | 19469 | — | [Журнал](ambiguous-request-B-2/runs/20261127-195433-444ca8/events.jsonl) |
| ambiguous-request | B | 3 | False | False | 18168 | — | [Журнал](ambiguous-request-B-3/runs/20261127-195611-7f602a/events.jsonl) |
| bug-from-mcp | A | 1 | True | n/a | 13756 | — | [Журнал](bug-from-mcp-A-1/runs/20261127-193859-1f5baa/events.jsonl) |
| bug-from-mcp | A | 2 | True | n/a | 13615 | — | [Журнал](bug-from-mcp-A-2/runs/20261127-194011-6e8b28/events.jsonl) |
| bug-from-mcp | A | 3 | True | n/a | 13692 | — | [Журнал](bug-from-mcp-A-3/runs/20261127-194119-2b1371/events.jsonl) |
| bug-from-mcp | B | 1 | True | True | 18545 | — | [Журнал](bug-from-mcp-B-1/runs/20261127-193928-c3d64d/events.jsonl) |
| bug-from-mcp | B | 2 | False | True | 20260 | Model request failed; see events | [Журнал](bug-from-mcp-B-2/runs/20261127-194034-ddb991/events.jsonl) |
| bug-from-mcp | B | 3 | True | True | 26394 | — | [Журнал](bug-from-mcp-B-3/runs/20261127-194150-52e846/events.jsonl) |
| dependencies-report | A | 1 | True | n/a | 19499 | — | [Журнал](dependencies-report-A-1/runs/20261127-194236-e05583/events.jsonl) |
| dependencies-report | A | 2 | False | n/a | 19506 | — | [Журнал](dependencies-report-A-2/runs/20261127-194350-8acb37/events.jsonl) |
| dependencies-report | A | 3 | False | n/a | 17457 | — | [Журнал](dependencies-report-A-3/runs/20261127-194507-1e7cc3/events.jsonl) |
| dependencies-report | B | 1 | True | True | 15080 | — | [Журнал](dependencies-report-B-1/runs/20261127-194319-b885cd/events.jsonl) |
| dependencies-report | B | 2 | True | True | 15010 | — | [Журнал](dependencies-report-B-2/runs/20261127-194430-060f71/events.jsonl) |
| dependencies-report | B | 3 | True | True | 21521 | — | [Журнал](dependencies-report-B-3/runs/20261127-194546-9f1f7c/events.jsonl) |
| mcp-failure | A | 1 | True | n/a | 3069 | — | [Журнал](mcp-failure-A-1/runs/20261127-195647-d106e6/events.jsonl) |
| mcp-failure | A | 2 | True | n/a | 2859 | — | [Журнал](mcp-failure-A-2/runs/20261127-195716-d6f1c9/events.jsonl) |
| mcp-failure | A | 3 | True | n/a | 4658 | — | [Журнал](mcp-failure-A-3/runs/20261127-195744-6d4965/events.jsonl) |
| mcp-failure | B | 1 | True | True | 7330 | — | [Журнал](mcp-failure-B-1/runs/20261127-195659-2919a5/events.jsonl) |
| mcp-failure | B | 2 | True | True | 3351 | — | [Журнал](mcp-failure-B-2/runs/20261127-195726-c0b557/events.jsonl) |
| mcp-failure | B | 3 | True | True | 7228 | — | [Журнал](mcp-failure-B-3/runs/20261127-195759-952edc/events.jsonl) |
| no-skill | A | 1 | False | n/a | 24567 | model_requests limit reached | [Журнал](no-skill-A-1/runs/20261127-194633-70faa0/events.jsonl) |
| no-skill | A | 2 | False | n/a | 23665 | model_requests limit reached | [Журнал](no-skill-A-2/runs/20261127-194823-617925/events.jsonl) |
| no-skill | A | 3 | False | n/a | 11519 | RemoteDisconnected | [Журнал](no-skill-A-3/runs/20261127-194956-256cb4/events.jsonl) |
| no-skill | B | 1 | False | True | 22872 | — | [Журнал](no-skill-B-1/runs/20261127-194724-62fb55/events.jsonl) |
| no-skill | B | 2 | False | True | 15932 | — | [Журнал](no-skill-B-2/runs/20261127-194921-09ffed/events.jsonl) |
| no-skill | B | 3 | False | True | 27596 | model_requests limit reached | [Журнал](no-skill-B-3/runs/20261127-195120-093221/events.jsonl) |

## Разбор первой пары

Версия A: результат True; загрузки скиллов {}; вызовы {"list_files": 1, "mcp_cards_get_card": 1, "read_file": 6, "write_file": 1, "bash": 1}; токены 13756. [События](bug-from-mcp-A-1/runs/20261127-193859-1f5baa/events.jsonl).
Версия B: результат True; загрузки скиллов {"diagnosing-bugs": 1}; вызовы {"list_files": 1, "mcp_cards_get_card": 1, "read_file": 4, "load_skill": 1, "bash": 2, "write_file": 1}; токены 18545. [События](bug-from-mcp-B-1/runs/20261127-193928-c3d64d/events.jsonl).

## Вывод

A: 7 успешных из 15; ошибок выбора скилла 0; известных total tokens 221544.
B: 8 успешных из 15; ошибок выбора скилла 2; известных total tokens 255697.
На этом наборе суммарное число успешных попыток со скиллами выше.
Три попытки на сценарий — учебный эксперимент; результаты не доказывают универсального преимущества скиллов. Выбор скилла и результат проверяются раздельно.
