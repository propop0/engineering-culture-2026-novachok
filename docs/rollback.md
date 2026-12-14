# Відкат 0.1.1 на 0.1.0

## Що сталось

О 03:23:49 запущено реліз v0.1.1 стандартною командою:

```bash
docker run --rm -p 8000:8000 ghcr.io/propop0/engineering-culture-2026-novachok:v0.1.1
```

Контейнер упав на старті застосунку з таким логом:

```text
Стартує Starter Service, оточення
INFO:     Started server process [1]
INFO:     Waiting for application startup.
ERROR:    Traceback (most recent call last):
  File "/app/src/app/config.py", line 42, in lifespan
    raise RuntimeError(
RuntimeError: Змінна оточення APP_ENV не задана. Сервіс не стартує без неї: задайте APP_ENV в оточенні контейнера, наприклад APP_ENV=local.
ERROR:    Application startup failed. Exiting.
```

## Як зрозуміли

Причину видно з одного рядка логу (зрозуміло приблизно за 10 секунд після падіння):

```text
RuntimeError: Змінна оточення APP_ENV не задана. Сервіс не стартує без неї: задайте APP_ENV в оточенні контейнера, наприклад APP_ENV=local.
```

## Що зробили

Повернули попередню робочу версію v0.1.0 з GHCR:

```bash
docker run --rm -p 8000:8000 ghcr.io/propop0/engineering-culture-2026-novachok:v0.1.0
```

Сервіс піднявся (Uvicorn running on http://0.0.0.0:8000), перевірка /health повертає {"status":"ok","version":"0.1.0"}.
Час від першого запуску v0.1.1 (03:23:49) до підняття v0.1.0 (03:25:18) — близько 2 хв (1 хв 29 с).

## Що далі

Версія v0.1.1 працює коректно, якщо передати змінну оточення APP_ENV:

```bash
docker run --rm -p 8000:8000 -e APP_ENV=production ghcr.io/propop0/engineering-culture-2026-novachok:v0.1.1
```

У README.md залишено перевірену команду запуску v0.1.0, щоб сервіс стартував однією командою без додаткових параметрів.

## Що зробили б інакше

Додав би в ci.yml димову перевірку реального старту зібраного контейнера (docker run і запит на /health), бо pytest не піднімає lifespan сервера й не ловить такі падіння. У release notes для v0.1.1 явно виділив би зміну як ламаючу конфігурацію з готовим прикладом прапорця -e APP_ENV=production.
