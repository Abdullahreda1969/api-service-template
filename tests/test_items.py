from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
HEADERS = {"X-API-Key": "changeme"}


def test_create_and_delete_item():
    payload = {"name": "widget", "description": "test item", "price": 9.99}
    r = client.post("/api/v1/items", json=payload, headers=HEADERS)
    assert r.status_code == 201
    item_id = r.json()["id"]

    r = client.get("/api/v1/items", headers=HEADERS)
    assert r.status_code == 200
    assert any(x["id"] == item_id for x in r.json())

    r = client.delete(f"/api/v1/items/{item_id}", headers=HEADERS)
    assert r.status_code == 204


def test_rejects_missing_api_key():
    r = client.get("/api/v1/items")
    assert r.status_code == 422
