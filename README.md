# my-fastapi-project

Учебный сервис заявок на обработку текста.\
Стек: **FastAPI**, **PostgreSQL**, **SQLAlchemy 2.x (async)**, **Alembic**, **Pydantic v2**.

---

## Назначение и текущий объём функциональности

Сервис принимает заявки (`POST /requests`), сохраняет их в PostgreSQL и отдаёт
по идентификатору (`GET /requests/{request_id}`). Используется как учебный/внутренний
сервис обработки текстовых запросов.

**Реализовано сейчас:**

- `GET /health` — проверка сервиса на жизнеспособность.
- `POST /requests` — создание заявки (`title`, `text`), ответ `201` + модель `ProcessingRequestRead`.
- `GET /requests/{request_id}` — получение заявки по `id`, ответ `200` или `404`.
- Валидация входа через Pydantic: `title` (1…150 символов), `text` (1…10 000 символов),
  запрет пробельных значений, `extra="forbid"` (лишние поля → `422`).
- Хранение в PostgreSQL, миграции Alembic.
- Тесты по слоям: `api`, `service`, `database`, `alembic`.
- Оркестратор `run_tests.py` — последовательный прогон всех маркеров + сводная статистика.

---

## Требования

- **Python 3.13**.
- **PostgreSQL 16**.
- **Docker** — для запуска PostgreSQL (для Windows необходим WSL2).
- **pip** (или `uv`, `poetry` — команды ниже на pip).

---

## Установка зависимостей

Зависимости разделены на прод и dev:

```bash
# Прод-зависимости
pip install -r requirements.txt

# Dev-зависимости (тесты, линтеры)
pip install -r requirements-dev.txt
```

---

## Переменные окружения

`.env.example` & `.env`:

```bash
cp .env.example .env
```

`.env.example`:

```dotenv
# Подключение к PostgreSQL (asyncpg-драйвер)
URL_DB=postgresql+asyncpg://user:password@host:port/name_db
```

Сервис читает `URL_DB`.
`.env` через `python-dotenv` в `core.config`.

---

## Запуск PostgreSQL

### Docker

```bash
docker run --name name \
  -e POSTGRES_USER=username \
  -e POSTGRES_PASSWORD=password \
  -e POSTGRES_DB=name_db \
  -p port \
  -d postgres:16-alpine
```

Проверка готовности:

```bash
docker exec -it name pg_isready -U username
```

Остановка/удаление:

```bash
docker stop name && docker rm name
```

### Подключение к учебной базе

После старта контейнера база `name_db` уже создана.\
Строка подключения для
приложения — та, что в `URL_DB`:

```
postgresql+asyncpg://user:password@host:port/name_db
```

Проверить подключение вручную:

```bash
docker exec -it name psql -U username -d name_db -c "\dt"
```

---

## Миграции Alembic

Конфигурация — `alembic.ini` в корне проекта. В нём должно быть:

```ini
[alembic]
prepend_sys_path = .
script_location = alembic
```

`prepend_sys_path = .` нужен, чтобы `alembic` видел пакеты проекта (`api`, `core`,
`repositories`, …) при импорте `Base.metadata` в `alembic/env.py`.

Команды:

```bash
# Применить все миграции до head
alembic upgrade head

# Откатить последнюю
alembic downgrade -1

# Откатить всё
alembic downgrade base

# Создать новую миграцию (автогенерация по моделям)
alembic revision --autogenerate -m "add requests table"

# История
alembic history --verbose
```

---

## Запуск API

Через `fastapi-cli`:

```bash
fastapi dev api/main.py --port 8001
```

Часто бывает, что дефолтный порт 8000 занят.

После запуска сервис доступен на `http://127.0.0.1:8001`(или ваш порт).

---

## Документация API

FastAPI генерирует интерактивную документацию автоматически:

- **Swagger UI** — <http://127.0.0.1:8000/docs>
- **ReDoc** — <http://127.0.0.1:8000/redoc>
- **OpenAPI JSON** — <http://127.0.0.1:8000/openapi.json>

---

## Пример: создать и получить заявку

### Создание

```bash
curl -X POST http://127.0.0.1:8000/requests \
  -H "Content-Type: application/json" \
  -d '{"title": "Тестовая заявка", "text": "Текст для обработки"}'
```

Ответ (`201 Created`):

```json
{
  "id": 1,
  "title": "Тестовая заявка",
  "text": "Текст для обработки",
  "status": "created",
  "created_at": "2026-12-30T10:00:00+00:00"
}
```

> **PowerShell:** `curl` — алиас на `Invoke-WebRequest`, синтаксис другой.
> Используйте `curl.exe` (полный путь) или:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/requests `
  -ContentType "application/json" `
  -Body '{"title": "Тестовая заявка", "text": "Текст для обработки"}'
```

### Получение

```bash
curl http://127.0.0.1:8000/requests/1
```

Ответ (`200 OK`) — тот же объект `ProcessingRequestRead`.

Несуществующий `id`:

```bash
curl -i http://127.0.0.1:8000/requests/999999
```

```
HTTP/1.1 404 Not Found
{"detail": "Запрос не найден"}
```

### Проверка живости

```bash
curl http://127.0.0.1:8000/health
# {"status":"ok"}
```

---

## Тестирование

### Команды

```bash
pytest

# Конкретный маркер
pytest -m api
pytest -m service
pytest -m database
pytest -m alembic

# Оркестратор: последовательный прогон всех маркеров + статистика
python run_tests.py
```

`python run_tests.py` — точка входа, которая запускает `pytest -m <marker>` для
каждого маркера в отдельном подпроцессе, собирает JSON-отчёты (`pytest-json-report`)
и печатает помодульную и общую статистику в конце.

### Тестовое окружение по маркерам

| Маркер     | Что тестирует                                                                                                               | БД / инфраструктура                                                                                                               |
|------------|-----------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| `api`      | HTTP-контракт: статусы, форма ответа, валидация                                                                             | In-memory SQLite (фикстура `engine`, `scope="function"`), `client` через `ASGITransport`, `app.dependency_overrides[get_session]` |
| `service`  | `RequestService`: `get_item`, `write`, `delete_all_entries`                                                                 | In-memory SQLite, без HTTP                                                                                                        |
| `database` | Модель `Requests` + `RequestRepository` (CRUD, транзакции, типы)                                                            | In-memory SQLite                                                                                                                  |
| `alembic`  | Встроенные тесты `pytest-alembic` (`single_head_revision`, `upgrade`, `model_definitions_match_ddl`, `up_down_consistency`) | SQLite in-memory **или** PostgreSQL в `testcontainers` (зависит от конфигурации фикстуры `alembic_engine`)                        |

**Ключевые моменты:**

- Быстрые маркеры (`api`, `service`, `database`) работают на in-memory SQLite и
  **не требуют Docker**. Каждый тест получает свежую БД (`scope="function"`), поэтому
  тесты изолированы.
- Тесты `alembic` требуют либо SQLite (если `alembic_engine` настроен на него),
  либо Docker (если на PostgreSQL). При отсутствии Docker тесты помечаются
  `skipped` (через `pytest.skip` в фикстуре).
- Конфигурация pytest — в `pyproject.toml`:
- `asyncio_mode = "auto"`,\
  `asyncio_default_fixture_loop_scope = "function"`,
- `strict = true`,\
  `markers = [api, service, database, alembic, other]`,
- `pythonpath = ["."]`.

### Если Docker недоступен

- `alembic` (на PostgreSQL) будут `skipped` или `error` — это ожидаемо.
- Быстрые маркеры (`api`, `service`, `database`) продолжат работать.
- Для CI без Docker можно запускать `python run_tests.py`, исключив `alembic` из списка `MARKERS`, либо добавив
  `-m "not not alembic"`.

---

## Структура проекта

```
my-fastapi-project/
├── api/
│   ├── __init__.py
│   └── main.py                  # FastAPI app, эндпоинты /health, /requests
├── core/
│   ├── __init__.py
│   ├── config.py
│   └── database.py              # get_session, Base, engine (prod)
├── schemas/
│   ├── __init__.py
│   ├── ProcessingRequestCreate.py
│   └── ProcessingRequestRead.py
├── service/
│   ├── __init__.py
│   └── request_service.py       # RequestService: get_item, write, delete_all_entries
├── repositories/
│   ├── __init__.py
│   ├── Table_Request.py         # ORM-модель Requests
│   └── ProcessingRequest.py     # RequestRepository: create, get_by_id, delete_all_entries
├── src/
│   └── migrations/                # миграции
│       ├── versions/
│       │   └── some_version_of_migrations.py
│       ├── env.py
│       └── script.py.mako
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # engine, session, client, make_payload, boundary_*
│   ├── generators.py            # random_request_payload, boundary_values
│   ├── test_api.py              # pytestmark = pytest.mark.api
│   ├── test_service.py          # pytestmark = pytest.mark.service
│   ├── test_database.py         # pytestmark = pytest.mark.database
│   └── test_migrations.py       # pytestmark = pytest.mark.alembic
│
├── run_tests.py                 # оркестратор прогона по маркерам
├── pyproject.toml               # конфиг pytest
├── requirements.txt             # прод-зависимости
├── requirements-dev.txt         # dev-зависимости (тесты, линтеры)
├── .env.example
├── alembic.ini
└── README.md
```

---
