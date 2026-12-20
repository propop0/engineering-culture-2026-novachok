"""Структуроване JSON-логування та лічильники метрик у пам'яті."""

import json
import logging
import math
import sys
from collections import deque
from contextvars import ContextVar
from datetime import datetime, timezone
from threading import Lock
from typing import Any

request_id_var: ContextVar[str | None] = ContextVar("request_id", default=None)

_STANDARD_ATTRS = frozenset(logging.LogRecord("", 0, "", 0, "", (), None).__dict__)


class JsonFormatter(logging.Formatter):
    """Форматує кожен запис логу в один рядок JSON."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname.lower(),
            "event": getattr(record, "event", record.getMessage()),
        }
        req_id = getattr(record, "request_id", None) or request_id_var.get()
        if req_id is not None:
            payload["request_id"] = req_id

        for key, value in record.__dict__.items():
            if key not in _STANDARD_ATTRS and key not in {"event", "request_id"}:
                payload[key] = value

        return json.dumps(payload, ensure_ascii=False)


def configure_logger() -> logging.Logger:
    """Налаштовує логер застосунку на вивід JSON у stdout."""
    logger = logging.getLogger("app")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    logger.handlers.clear()
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    logger.addHandler(handler)
    return logger


class MetricsStore:
    """Лічильники запитів, 5xx-помилок, кодів відповідей і тривалості (p95)."""

    def __init__(self, max_samples: int = 10_000) -> None:
        self._lock = Lock()
        self._requests_total = 0
        self._errors_total = 0
        self._status_codes: dict[str, int] = {}
        self._durations_ms: deque[float] = deque(maxlen=max_samples)

    def record(self, status: int, duration_ms: float) -> None:
        with self._lock:
            self._requests_total += 1
            if status >= 500:
                self._errors_total += 1
            code_key = str(status)
            self._status_codes[code_key] = self._status_codes.get(code_key, 0) + 1
            self._durations_ms.append(duration_ms)

    def snapshot(self) -> dict[str, Any]:
        with self._lock:
            samples = sorted(self._durations_ms)
            if not samples:
                p95 = 0.0
            else:
                index = max(0, min(len(samples) - 1, math.ceil(0.95 * len(samples)) - 1))
                p95 = round(samples[index], 2)
            return {
                "requests_total": self._requests_total,
                "errors_total": self._errors_total,
                "status_codes": dict(sorted(self._status_codes.items())),
                "duration_ms_p95": p95,
            }


logger = configure_logger()
metrics = MetricsStore()
