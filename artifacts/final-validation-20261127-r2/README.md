# Итоговая проверка, protocol v3

Новые 30 A/B + 30 old/new на отдельном снимке окончательного кода. Предыдущая серия protocol v2 сохранена в ../final-validation-20261127: она выявила ложный отказ оценщика на повествовательном тире.

В protocol v3 формат JSON явно указан в запросах dependencies-report и mcp-failure. Проверка MCP требует реального вызова cards/get_card с MISSING, ошибки инструмента, неизменного workspace и JSON с status=unavailable, title=null, description=null. Эвристический анализ прозы удалён. Форматы одинаковы для A/B и old/new и зафиксированы до первого trial. Условия принятия кандидата не менялись.

- source/ — точный снимок кода, тестов, MCP, маркета, фикстур.
- source-manifest.json — SHA-256 исходников до запуска.
- grader-fix.diff — изменение оценщика и тестов относительно предыдущей серии.
- tests.log, mypy.log, ruff.log, node.log — проверки перед запуском (59 тестов).
- boundary-checks.json — отрицательные проверки MCP и discovery.
- ab/ и update/eval/ — все настоящие попытки и журналы.
- installed-skills/ — изолированная копия установленного набора, рабочие скиллы проекта не изменяются.

Запуск или продолжение из корня проекта:

```bash
.venv/bin/python artifacts/final-validation-20261127-r2/run_final.py ab
.venv/bin/python artifacts/final-validation-20261127-r2/run_final.py update
.venv/bin/python artifacts/final-validation-20261127-r2/verify.py
```

Готовые trials повторно не вызывают LLM. Новый запуск требует личного config.yaml вне артефактов. Дополнительный путь передаётся через --config. Сохранённые результаты читаются без ключа. Абсолютные пути привязаны к месту выполнения; после переноса проекта создавайте новую серию в новой папке.
