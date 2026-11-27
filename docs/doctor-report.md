# Находки доктора на настоящих trials

Доктор использует правила, не вызывает LLM и расходует 0 модельных токенов. Избыточный расход не оценивается: основание находки — события, а не предположение о «лишних» токенах.

## repeated_errors

Запуск: artifacts/eval-ab/ambiguous-request-A-1. [События](../artifacts/eval-ab/ambiguous-request-A-1/runs/20261127-195228-b60a13/events.jsonl).

Повторные ошибки read_file; причина требует проверки. Проверить аргументы, доступ и стратегию повторных попыток. Количество: 2. Event IDs: 3493e6abd5734209b442baf9ba4ab774, b78491c061bd49f5a2051f364c44e10b.

Usage запуска: 19332 total tokens; полнота complete.

## normal

Запуск: artifacts/eval-ab/bug-from-mcp-B-1. [События](../artifacts/eval-ab/bug-from-mcp-B-1/runs/20261127-193928-c3d64d/events.jsonl).

Находок нет: исправление завершено успешной проверкой, повторных ошибок инструмента нет.

Usage запуска: 18545 total tokens; полнота complete.

## unverified_changes

Запуск: artifacts/eval-ab/dependencies-report-A-1. [События](../artifacts/eval-ab/dependencies-report-A-1/runs/20261127-194236-e05583/events.jsonl).

Повторные ошибки read_file; причина требует проверки. Проверить аргументы, доступ и стратегию повторных попыток. Количество: 2. Event IDs: 99084b52bc9246fab320068cb71268a3, 9e370ce8d0af452fb77ffff77e23b785.

Повторные ошибки bash; причина требует проверки. Проверить аргументы, доступ и стратегию повторных попыток. Количество: 2. Event IDs: cbf35b032571493d9f5fe0f7b9e52c14, 2962fb8d037842ccaba1a3c42963f65e.

После изменений не зафиксирована успешная проверка bash. Добавить проверку результата после последнего изменения. Количество: 1. Event IDs: 609f64f944064cbe8ce7a24034e1b273.

Usage запуска: 19499 total tokens; полнота complete.

