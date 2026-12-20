# ADR 0003. Обмеження довжини поля description до 2000 символів

## Статус

Accepted, 20.12.2026, [https://github.com/propop0/engineering-culture-2026-novachok/pull/TBD](https://github.com/propop0/engineering-culture-2026-novachok/pull/TBD)

## Контекст

У моделі ItemCreate (src/app/models.py) поле title мало обмеження 200 символів, а description приймало рядок довільної довжини. Через зберігання в пам'яті (InMemoryStorage) без автентифікації клієнт міг надсилати великі тіла запитів у POST /items і вичерпувати пам'ять процесу (OWASP A06:2025).

## Рішення

Додано верхню межу Field(default="", max_length=2000) для description у src/app/models.py (PR #28) та автотести на 2000 і 2001 символ у tests/test_owasp_description_limit.py.

## Наслідки

Запити з описом довшим за 2000 символів отримують 422 Unprocessable Entity. Обмеження одного поля не захищає від великої кількості окремих записів. Переглянути рішення, якщо з'явиться база даних, пагінація або rate limiting.
