# Runbook

## Як запустити

Локально:

```bash
make run
```

З релізного контейнера:

```bash
docker run --rm -p 8000:8000 ghcr.io/propop0/engineering-culture-2026-novachok:v0.1.0
```

## Як перевірити, що сервіс живий

Перевірка `/health` скриптом (код виходу `0` — сервіс живий, ненульовий — ні):

```bash
python3 tools/healthcheck.py http://127.0.0.1:8000
```

Або напряму через `curl` (очікувана відповідь `{"status":"ok","version":"0.1.0"}`):

```bash
curl -fsS http://127.0.0.1:8000/health
```

Подивитися поточний стан і лічильники запитів/помилок:

```bash
curl -fsS http://127.0.0.1:8000/metrics
```

## Де логи

Сервіс пише структуровані JSON-логи (по одному рядку на запит із полями `ts`, `level`, `event`, `request_id`, `method`, `path`, `status`, `duration_ms`) у `stdout` термінала або у файл перенаправлення (наприклад, `make run > service.log 2>&1`). Власний access-лог uvicorn вимкнений.

Пошук помилок клієнта та сервера у файлі логу:

```bash
grep '"status": 500' service.log | head -5
grep '"status": 404' service.log | head -5
```

Для контейнера у фоні:

```bash
docker logs -f <container_id>
```

## Як відкотити реліз

Повний порядок у [docs/rollback.md](rollback.md). Перша команда повернення на `v0.1.0`:

```bash
docker run --rm -p 8000:8000 ghcr.io/propop0/engineering-culture-2026-novachok:v0.1.0
```

## Сервіс віддає 500

Як побачити масштаб і причину в логах та метриках:

```bash
curl -fsS http://127.0.0.1:8000/metrics
grep -c '"status": 500' incident.log
grep '"status": 500' incident.log | head -5
```

Що зробити першим (знайти останню зміну, відкотити і перевірити відновлення):

```bash
git log --oneline -5 main
git revert --no-edit <commit_hash>
python3 tools/healthcheck.py http://127.0.0.1:8000
python3 tools/load.py --seconds 120
```
