# AI-in-Software-Engineering

## Mini Issue Tracker

Локальний REST-сервіс для створення, перегляду, редагування й фільтрації заявок. Команда може змінювати статуси, призначати виконавців та додавати коментарі.

## ЛР4 · Швидке відтворення для викладача

[Звіт](docs/lab-04.md) · [Аудит](reports/lr4/audit.md) · [Захист](docs/lab-04-defense.md) · [Простежуваність](docs/traceability.csv)

Версія для здавання — lab04-triage. Почніть у корені клону. Перевірено на Linux, Python 3.12.14. Для PowerShell 5.1 наведено еквівалентні команди, Windows у середовищі перевірки не було. Перший pip install потребує доступу до PyPI або локальних пакетів. Далі API, pytest, класифікатор і демонстрації працюють без мережі та ключів. Swagger UI може потребувати CDN для CSS і JS, тому без мережі використовуйте локальний /openapi.json і консольні демонстрації.

### Windows PowerShell 5.1

```powershell
Set-Location .\LB2\Mini-Issue-Tracker
py -3.12 -m venv .venv
$py = '.\.venv\Scripts\python.exe'
& $py -m pip install -r requirements-lock.txt
& $py -m pip check
& $py -m pytest -q
& $py -m scripts.evaluate_triage --out reports/lr4/replay
& $py -m scripts.demo_fallback
& $py -m scripts.compare_agent --out reports/lr4/agent-replay
& $py -m ruff check app tests scripts
& $py -m bandit -r app scripts
& $py -m coverage run --branch --source=app -m pytest -q
& $py -m coverage report -m
& $py -m uvicorn app.main:app --host 127.0.0.1 --port 8000
# В іншому вікні PowerShell
Start-Process 'http://127.0.0.1:8000/docs'
```

### Linux

```bash
cd LB2/Mini-Issue-Tracker
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip check
python -m pytest -q
python -m scripts.evaluate_triage --out reports/lr4/replay
python -m scripts.demo_fallback
python -m scripts.compare_agent --out reports/lr4/agent-replay
python -m ruff check app tests scripts
python -m bandit -r app scripts
python -m coverage run --branch --source=app -m pytest -q
python -m coverage report -m
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
# В іншому терміналі з графічним сеансом
xdg-open http://127.0.0.1:8000/docs
```

Усі подальші приклади виконуються з LB2/Mini-Issue-Tracker/. Зупинка сервера — Ctrl+C. demo_fallback показує baseline на одній заявці. compare_agent запускає обидва алгоритми й записує чотири рядки. Для повторів оберіть інше значення --out, щоб не замінити попередній повтор. Первинні матеріали зберігаються в stage3 і stage4. На контрольних даних точність пари 11/20, Macro-F1 категорій 0,9495. За синтетичним mock якість LLM не оцінюється.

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

## ЛР4 · Локальна рекомендація

[FR-08](LB1/docs/requirements.md#fr08) допомагає людині оцінити заявку. [Маршрут](LB1/docs/api-contract.md#triage) реалізовано. Модуль app/triage.py працює без БД, мережі й ключів.

Класифікатор читає лише title та description. Для кожного слова без урахування регістру зараховується один бал кожній картці зі збігом початку слова. Класифікатор обирає перший збіг у порядку account (вхід та права, навіть через API), backend (сервер і збереження), frontend (інтерфейс), other (документація або невідомий компонент). Пошук окремо сортує за спаданням балів, за рівності використовує той самий порядок. Бере до двох додатних результатів або лише C-OTHER. Prompt містить правила, ID й тексти карток та окремий JSON з недовіреними даними.

Пріоритет визначають наслідки. Ознаки підтвердженої втрати даних, порушення доступу або загального блокування без альтернативи дають high. Частковий збій, обхідний шлях чи брак доказів дають medium. Для low потрібні ознаки косметичного дефекту, описки чи побажання та справності функцій. Саме слово high нічого не підвищує. Підсумок — витяг з опису до 160 символів. Мову й точність перевіряє людина.

З кореня застосунку в активному Python 3.12 venv встановіть залежності через `python -m pip install -r requirements-lock.txt`. Далі автономно:

```sh
python -m pytest -q tests/test_triage.py
python -m pytest -q
python -m ruff check app tests
```

### POST /issues/{id}/triage

Запустіть `python -m uvicorn app.main:app --host 127.0.0.1 --port 8000`. На порожній базі перша заявка матиме ID 1. Для наявної бази підставте ID з відповіді POST.

```sh
curl -X POST http://127.0.0.1:8000/issues -H 'Content-Type: application/json' -d '{"title":"API та кнопка","description":"Сервер працює частково."}'
curl -X POST http://127.0.0.1:8000/issues/1/triage
```

Приклад HTTP 200 з локального тесту. Час залежить від запуску.

```json
{
  "issue_id": 1,
  "suggestion": {
    "category": "backend",
    "priority": "medium",
    "summary": "Сервер працює частково."
  },
  "source": "rule_based",
  "fallback_used": true,
  "error_code": "disabled",
  "needs_review": true,
  "retrieved_card_ids": [],
  "latency_ms": 3.4523369999988063
}
```

Без провайдера (disabled) правила спрацьовують одразу. Щоб відтворити mock, задайте в тесті `client.app.state.triage_provider = MockLLM(raw)` з app.triage. Черга приймає рядки JSON, TimeoutError() та ConnectionError(). Одна спроба без повторів. Перевищення 4096 байтів UTF-8 перевіряється до розбору, помилка формату дає invalid_output. Тайм-аут і недоступність дають timeout та unavailable. Резервна порада зберігає HTTP 200. Для невідомого ID отримуємо 404 без викликів. Валідні хибні мітки залишаються в результаті mock. Перед будь-яким PATCH перевірте зміст поради.

```sh
python -m pytest -q tests/test_triage_api.py tests/test_triage.py::test_semantic_mismatch
python -m bandit -r app
python -m coverage run --branch --source=app -m pytest -q
python -m coverage report -m
```

[Звіт ЛР4](docs/lab-04.md) · [Перевірки](reports/lr4/)

### ЛР4 · Контрольний експеримент

З кореня застосунку в активному середовищі з requirements-lock.txt виконайте офлайн:

```sh
python -m scripts.evaluate_triage --out reports/lr4/replay
python -m pytest -q tests/test_evaluation.py
python -m pytest -q
python -m ruff check app tests scripts
python -m bandit -r app scripts
git diff --check bd8f75e
```

Використовуйте новий каталог для кожного прогону. Скрипт записує control і variants у CSV та JSONL, metrics.json і створює review.csv, якщо такого бланка ще немає. [Зафіксовані дані](reports/lr4/stage3/) та [методика й аналіз](docs/lab-04.md) стосуються 20 заявок. Категорія й Hit@2 — 95%, пріоритет — 60%, обидві мітки — 55%. Мітки mock задаються сценарієм. Час і дати створення можуть відрізнятися між запусками. Текст summary слід трактувати як недовірені дані.

### ЛР4 · Агентний режим (§9)

Налаштування незалежні. На екземплярі FastAPI після create_app() задайте `app.state.triage_algorithm = "agent"` або `"baseline"` (типово). Для disabled залиште `app.state.triage_provider = None`, для mock передайте екземпляр MockLLM з чергою відповідей. Дані HTTP-запиту не керують конфігурацією. Не діліть одну чергу між паралельними сценаріями.

Приклад для однієї наявної заявки в локальному тесті:

```python
from app.triage import MockLLM

client.app.state.triage_algorithm = "agent"
client.app.state.triage_provider = MockLLM(
    '{"action":"lookup_card","card_id":"C-ACCOUNT"}',
    '{"action":"finish","suggestion":{"category":"account","priority":"medium","summary":"Потрібне уточнення прав доступу."}}',
)
response = client.post("/issues/1/triage")
```

Запуск із кореня застосунку в активному середовищі. Демонстрація сама створює тимчасову БД, запускає обидва алгоритми і друкує таблицю.

```sh
python -m scripts.compare_agent --out reports/lr4/agent-replay
python -m pytest -q tests/test_agent.py tests/test_triage.py::test_agent_repeated_lookup
python -m pytest -q
python -m ruff check app tests scripts
python -m bandit -r app scripts
python -m coverage run --branch --source=app -m pytest -q
python -m coverage report -m
```

[Схема](LB1/docs/architecture.md#agent) · [Порівняння](reports/lr4/stage4/comparison.md) · [Приклади запитів](reports/lr4/stage4/prompts.json)
