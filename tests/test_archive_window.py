"""Регресійні тести для RecentWindow після ротації вікна."""

import time

from app.archive import WINDOW_SECONDS, RecentWindow


def test_window_returns_average_every_third_call() -> None:
    win = RecentWindow()
    assert win.observe(1) is None
    assert win.observe(2) is None
    assert win.observe(3) == 2.0


def test_window_does_not_fail_after_rotation() -> None:
    win = RecentWindow()
    # Симулюємо завершення першого 90-секундного вікна без очікування в реальному часі.
    win._started = time.monotonic() - WINDOW_SECONDS - 1

    results = [win.observe(i) for i in range(1, 10)]
    assert results[2] == 2.0
    assert results[5] == 3.5
    assert results[8] == 5.0
