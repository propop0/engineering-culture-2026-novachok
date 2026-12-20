[![CI](https://github.com/propop0/engineering-culture-2026-novachok/actions/workflows/ci.yml/badge.svg)](https://github.com/propop0/engineering-culture-2026-novachok/actions/workflows/ci.yml)

# Трекер спільних витрат

## Призначення

Трекер спільних витрат — це вебсервіс на FastAPI для обліку спільних покупок і рахунків між кількома людьми. Сервіс дозволяє додавати витрати (`POST /items`), переглядати й фільтрувати список (`GET /items`), видаляти помилкові записи (`DELETE /items/{id}`), отримувати зведення (`GET /summary`) та перевіряти стан сервісу (`GET /health`). Кожна витрата має назву, опис (до 2000 символів), дату створення і статус розрахунку: `new`, `in_progress` або `done`.

## Вимоги

- Python 3.12+
- `make`
- Docker (для запуску релізного контейнера)

Альтернативно проєкт працює без локальних встановлень у **GitHub Codespaces**.

## Запуск

### Локально на чистому клоні

```bash
git clone https://github.com/propop0/engineering-culture-2026-novachok.git
cd engineering-culture-2026-novachok
cp .env.example .env
make run
```

Під час першого запуску автоматично створиться `.venv` і встановляться залежності. Сервіс доступний на `http://127.0.0.1:8000`, інтерактивна документація — на `http://127.0.0.1:8000/docs`.

### Запуск із релізу (Docker)

```bash
docker run --rm -p 8000:8000 ghcr.io/propop0/engineering-culture-2026-novachok:v0.1.0
```

### Перевірка, що сервіс живий

```bash
curl -fsS http://127.0.0.1:8000/health
```

Очікувана відповідь: `{"status":"ok","version":"0.1.0"}`.

## Конфігурація

Налаштування зчитуються зі змінних оточення (`src/app/config.py`). Скопіюйте `.env.example` у `.env` і за потреби заповніть значення; `.env` ігнорується git.

| Змінна | Що робить | За замовчуванням |
| --- | --- | --- |
| `APP_NAME` | Назва сервісу | `Starter Service` |
| `APP_ENV` | Назва оточення | `local` |
| `APP_HOST` | Хост сервера | `127.0.0.1` |
| `APP_PORT` | Порт сервера | `8000` |
| `APP_LOG_LEVEL` | Рівень логування | `info` |
| `APP_RELOAD` | Автоперезапуск при зміні коду (`0` або `1`) | `0` |
| `INTERNAL_API_KEY` | Ключ доступу до `GET /summary` (заголовок `X-Internal-Key`) | порожньо (`/summary` повертає `503`) |

## Тести

```bash
make test
make lint
```

У відповідь `pytest` виведе `47 passed` (усі тести зелені), а `ruff` — `All checks passed!`.

## Документація

- Локальна тека документації: [`docs/`](docs/)
- Сайт документації (GitHub Pages): https://propop0.github.io/engineering-culture-2026-novachok/
