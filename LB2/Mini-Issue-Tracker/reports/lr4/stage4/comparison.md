# Парні HTTP-прогони · MockLLM (синтетично)

| Запуск | Пара | Дії | Вибрано | Передано | Спроб | мс | БД незмінна |
|---|---|---|---|---|---:|---:|---|
| TRI-03-baseline | frontend/low | — | C-FRONTEND | C-FRONTEND | 1 | 0.5972 | так |
| TRI-03-agent | frontend/low | finish | — | — | 1 | 0.5228 | так |
| TRI-13-baseline | account/high | — | C-ACCOUNT | C-ACCOUNT | 1 | 0.3458 | так |
| TRI-13-agent | account/high | lookup_card → finish | — | C-ACCOUNT | 2 | 0.3828 | так |
