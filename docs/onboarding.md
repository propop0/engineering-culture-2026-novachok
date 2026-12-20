# Onboarding

## Звіт, який написав я

Проєкт: https://github.com/LyahovchukSergiy/sensor-log
Звіт: https://github.com/LyahovchukSergiy/sensor-log/issues/30
Час проходу: 22 хвилини.

## Зауваження про мій README

Звіт: https://github.com/propop0/engineering-culture-2026-novachok/issues/39
Час проходу: 7 хвилин (у GitHub Codespaces).

Що виправлено в `README.md` за результатами звіту:

1. У розділі «Запуск» додано `echo "APP_ENV=local" >> .env` після `cp .env.example .env`, а в таблиці «Конфігурація» зазначено, що `APP_ENV` є обов'язковою змінною без значення за замовчуванням.
2. Додано підрозділ «У Codespaces» (без зайвого `git clone`) та попередження, що Docker недоступний усередині Codespaces і що образ `v0.1.1` потребує `-e APP_ENV=production`.
3. Оновлено очікувану відповідь `GET /health` до `0.1.1` і прибрано захардкоджену кількість тестів (`47 passed`), щоб інструкція не застарівала після додавання нових тестів.
