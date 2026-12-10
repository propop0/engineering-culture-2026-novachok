from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_delete_item_removes_it_from_list():
    storage.clear()
    created = client.post("/items", json={"title": "Зайвий чек"})
    item_id = created.json()["id"]

    deleted = client.delete(f"/items/{item_id}")
    assert deleted.status_code == 204
    assert client.get(f"/items/{item_id}").status_code == 404
    assert client.get("/items").json() == []


def test_delete_same_item_twice_returns_404():
    storage.clear()
    created = client.post("/items", json={"title": "Дубль витрати"})
    item_id = created.json()["id"]

    assert client.delete(f"/items/{item_id}").status_code == 204
    assert client.delete(f"/items/{item_id}").status_code == 404
