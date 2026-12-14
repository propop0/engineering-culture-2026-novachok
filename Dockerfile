# Образ сервісу «Трекер спільних витрат» для відтворюваного запуску.
FROM python:3.12-slim

WORKDIR /app

# Конфігурація передається через змінні оточення, а не файлом .env у контейнері.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    APP_HOST=0.0.0.0

# Залежності ставляться окремим шаром до коду, щоб кешуватись між комітами.
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

# Запускаємо процес від непривілейованого користувача, а не від root.
RUN useradd --create-home --uid 1000 app && chown -R app:app /app
USER app

# Оголошуємо порт і піднімаємо сервіс через модуль app.
EXPOSE 8000
CMD ["python", "-m", "app"]
