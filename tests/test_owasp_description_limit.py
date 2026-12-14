from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_item_description_rejects_over_2000_chars():
    storage.clear()
    response = client.post(
        "/items",
        json={"title": "Занадто довгий опис", "description": "x" * 2001},
    )
    assert response.status_code == 422


def test_item_description_allows_2000_chars():
    storage.clear()
    response = client.post(
        "/items",
        json={"title": "Граничний опис", "description": "x" * 2000},
    )
    assert response.status_code == 201
