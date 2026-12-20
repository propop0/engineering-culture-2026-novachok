# Рев'ю патчу асистента (`src/app/reports.py`, `tests/test_reports.py`)

## Знахідка 1. Виклик неіснуючого методу `csv.writer.write_row`

Що не так. `src/app/reports.py:31` викликає `writer.write_row(_as_row(item))`, хоча у стандартному модулі `csv` існує метод `writerow` (як у рядку 28).

Чим загрожує. Щойно у сховищі з'являється хоча б один запис, `GET /reports/export.csv` падає з `AttributeError` і повертає HTTP 500.

Як перевірено. Через `TestClient` створив запис `POST /items` і викликав `GET /reports/export.csv` — отримав статус `500` і запис у логах з `"error": "AttributeError"`.

## Знахідка 2. Path Traversal через параметр `filename`

Що не так. `src/app/reports.py:65` передає неперевірений параметр `filename` у `os.path.join(EXPORT_DIR, filename)` та відкриває файл на запис.

Чим загрожує. Запит із `?filename=../traversal_proof.csv` дозволяє створювати та перезаписувати файли за межами каталогу `exports/`.

Як перевірено. Надіслав `GET /reports/export.csv?filename=../traversal_proof.csv` через `TestClient` — отримав статус `200`, і файл `traversal_proof.csv` створився поза `exports/` (`escaped: True`).

## Знахідка 3. Порожній тест, який завжди зелений

Що не так. `tests/test_reports.py:22` очищає сховище через `storage.clear()` без створення записів, тому цикл `for item in storage.list_all():` виконується 0 разів.

Чим загрожує. Тест проходить за будь-якої реалізації і приховує падіння `build_csv` на непорожньому списку.

Як перевірено. Запустив `make test` на початковому патчі — тест був зелений, хоча `GET /reports/export.csv` на непорожньому сховищі падав із `500`.

## Знахідка 4. Зайва складність (`ReportFormatterFactory`)

Що не так. `src/app/reports.py:45` вводить три класи (`ReportFormatter`, `CsvReportFormatter`, `ReportFormatterFactory`) і реєстр форматів заради єдиного захардкодженого виклику `ReportFormatterFactory.create("csv").render(...)`.

Чим загрожує. Ускладнює читання модуля та кожну наступну зміну експорту без реальних альтернативних форматів.

Як перевірено. Перевірив усі звернення до `ReportFormatterFactory` у `src/app/reports.py` — фабрика використовується лише в рядку 63 з константою `"csv"`.
