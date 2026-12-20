# AI-in-Software-Engineering

## Mini Issue Tracker

Локальний REST-сервіс для створення, перегляду, редагування й фільтрації заявок. Команда може змінювати статуси, призначати виконавців та додавати коментарі.

### Матеріали й структура

- [ЛР1 — вимоги та проєктування](LB1/docs/lab-01.md) · [вимоги](LB1/docs/requirements.md) · [архітектура](LB1/docs/architecture.md) · [API](LB1/docs/api-contract.md)
- [ЛР2 — реалізація](docs/lab-02.md) · [матриця](docs/traceability.csv) · [AI-журнал](docs/ai-log.md) · [експеримент](docs/experiment-lr2.csv)
- [Практична робота з UX/UI](pract/README.md)
- [app/](app/) — фабрика FastAPI у main.py, маршрути, схеми Pydantic, сервіс і доступ до SQLite через sqlite3.
- [tests/](tests/) — pytest, TestClient з httpx, окремі експериментальні перевірки.
- [.agents/skills/tracker-slice/](.agents/skills/tracker-slice/SKILL.md) — процедура та межі змін.

### Встановлення та запуск

Перевірена версія Python 3.12.14. Використовуйте Python 3.12, SQLite від 3.35 для RETURNING і доступ до PyPI. Версії залежностей наведено в [requirements-lock.txt](requirements-lock.txt). Запускайте з кореня проєкту. Активація середовища не потрібна.

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

**Linux**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
.venv/bin/python -m pip check
.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Відкрийте [Swagger UI](http://127.0.0.1:8000/docs) або [стан сервісу](http://127.0.0.1:8000/health). Для зупинки натисніть Ctrl+C.

### Приклади запитів

У другому терміналі PowerShell на тестовій копії проєкту створіть заявку, потім перегляньте вибірку.

```powershell
$base = 'http://127.0.0.1:8000'
Invoke-RestMethod "$base/users"
$issue = Invoke-RestMethod "$base/issues" -Method Post -ContentType 'application/json' -Body '{"title":"Example issue","priority":"high"}'
Invoke-RestMethod "$base/issues/$($issue.id)"
Invoke-RestMethod "$base/issues?status=OPEN&priority=high"
```

У Linux можна використати curl.

```bash
curl -H 'Content-Type: application/json' -d '{"title":"Example issue","priority":"high"}' http://127.0.0.1:8000/issues
curl 'http://127.0.0.1:8000/issues?status=OPEN&priority=high'
```

### Перевірки

У PowerShell задайте `$python = '.\.venv\Scripts\python.exe'`.

```powershell
& $python -m pytest -q
& $python -m pytest -q tests/experiment_lr2.py
& $python -m ruff check app tests --select E4,E7,E9,F,I
```

У Linux виконайте ті самі перевірки.

```bash
.venv/bin/python -m pytest -q
.venv/bin/python -m pytest -q tests/experiment_lr2.py
.venv/bin/python -m ruff check app tests --select E4,E7,E9,F,I
```

Основний запуск pytest не збирає experiment_lr2.py автоматично. Starlette попереджає про застарілу підтримку httpx у TestClient.

### Дані й обмеження

На старті Uvicorn створює data/app.db відносно поточного каталогу. Повторний запуск зберігає записи та довідник Agent A і Agent B. POST і PATCH змінюють дані. Для демонстрації використовуйте окрему копію. Тести передають create_app(db_path) шлях усередині pytest tmp_path. Для перевірки перезапуску повторно відкривається лише тимчасовий файл.

Навчальний сервіс працює локально на синтетичних даних без автентифікації. Ідентифікатор автора не засвідчує особу. Немає видалення, пагінації або інтеграції з LLM. Вибірки фільтруються в пам’яті. Не відкривайте сервіс для публічного доступу.
