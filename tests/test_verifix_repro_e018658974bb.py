from fastapi.testclient import TestClient

from app.main import app


def test_missing_order_total_returns_not_found():
    client = TestClient(app)

    response = client.get(
        "/api/orders/jkkhjk/total",
        params={"currency": "USD"},
    )

    assert response.status_code == 404
