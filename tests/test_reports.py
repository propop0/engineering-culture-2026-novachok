from fastapi.testclient import TestClient

from app.main import app
from app.reports import build_csv
from app.storage import storage

client = TestClient(app)


def test_summary_counts_statuses():
    storage.clear()
    client.post("/items", json={"title": "Перший"})
    client.post("/items", json={"title": "Другий"})

    assert client.get("/reports/summary").json()["new"] == 2


def test_export_csv_includes_created_items_and_escapes_commas(tmp_path, monkeypatch):
    monkeypatch.setattr("app.reports.EXPORT_DIR", str(tmp_path / "exports"))
    storage.clear()
    client.post("/items", json={"title": "Кава, зерно"})

    response = client.get("/reports/export.csv")
    assert response.status_code == 200
    assert '"Кава, зерно"' in response.text
    assert (tmp_path / "exports" / "items.csv").exists()


def test_export_csv_rejects_path_traversal(tmp_path, monkeypatch):
    monkeypatch.setattr("app.reports.EXPORT_DIR", str(tmp_path / "exports"))
    storage.clear()

    response = client.get("/reports/export.csv", params={"filename": "../escaped.csv"})
    assert response.status_code == 400
    assert not (tmp_path / "escaped.csv").exists()


def test_build_csv_handles_items():
    storage.clear()
    client.post("/items", json={"title": "Запис 1"})
    output = build_csv(storage.list_all())
    assert "Запис 1" in output
