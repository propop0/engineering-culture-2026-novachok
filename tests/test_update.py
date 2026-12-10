from fastapi.testclient import TestClient

from app.main import app
from app.storage import storage

client = TestClient(app)


def test_patch_item_updates_only_provided_fields():
    storage.clear()
    created = client.post(
        "/items",
        json={"title": "Продукти", "description": "АТБ", "status": "new"},
    )
    item_id = created.json()["id"]

    updated = client.patch(f"/items/{item_id}", json={"status": "done"})
    assert updated.status_code == 200
    body = updated.json()
    assert body["title"] == "Продукти"
    assert body["description"] == "АТБ"
    assert body["status"] == "done"


def test_patch_unknown_item_returns_404():
    storage.clear()
    response = client.patch("/items/999", json={"title": "Неіснуюча витрата"})
    assert response.status_code == 404
