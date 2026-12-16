from fastapi.testclient import TestClient

from app.main import app


def test_inventory_check_rejects_empty_items() -> None:
    client = TestClient(app, raise_server_exceptions=False)

    response = client.post("/api/inventory/check", json={"items": []})

    assert response.status_code == 422
