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

```bash
curl -fsS [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)
```

Очікувана відповідь: `{"status":"ok","version":"0.1.0"}`.

## Де логи

Логи uvicorn друкуються у stdout термінала, де запущено make run або docker run. Для контейнера у фоні:

```bash
docker logs -f <container_id>
```

## Як відкотити реліз

Повний порядок у [docs/rollback.md](rollback.md). Перша команда повернення на v0.1.0:

```bash
docker run --rm -p 8000:8000 ghcr.io/propop0/engineering-culture-2026-novachok:v0.1.0
```
