from fastapi.testclient import TestClient

from app.main import app
from app.models import ItemStatus
from app.storage import storage

client = TestClient(app)


def test_search_by_title_is_case_insensitive():
    storage.clear()
    client.post("/items", json={"title": "Кава в зернах"})
    client.post("/items", json={"title": "Оренда квартири"})

    response = client.get("/items", params={"q": "кАвА"})
    assert response.status_code == 200
    titles = [item["title"] for item in response.json()]
    assert titles == ["Кава в зернах"]


def test_search_combines_with_status_filter():
    storage.clear()
    statuses = [s.value for s in ItemStatus]
    first_status, second_status = statuses[0], statuses[-1]
    client.post("/items", json={"title": "Кава в офіс", "status": first_status})
    client.post("/items", json={"title": "Кава додому", "status": second_status})

    response = client.get("/items", params={"q": "кава", "status": second_status})
    assert response.status_code == 200
    titles = [item["title"] for item in response.json()]
    assert titles == ["Кава додому"]


def test_empty_search_query_returns_all_items():
    storage.clear()
    client.post("/items", json={"title": "Перший"})
    client.post("/items", json={"title": "Другий"})

    response = client.get("/items", params={"q": ""})
    assert response.status_code == 200
    assert len(response.json()) == 2
