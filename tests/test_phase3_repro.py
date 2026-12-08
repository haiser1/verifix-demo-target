from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, raise_server_exceptions=False)


def test_order_without_promo_defaults_to_no_discount() -> None:
    response = client.post(
        "/api/orders",
        json={
            "customer_id": "cust_42",
            "items": [{"sku": "sku_widget", "quantity": 1, "unit_price_cents": 1999}],
        },
    )
    assert response.status_code == 201
    body = response.json()
    assert body["promo_code"] == ""
    assert body["discount_cents"] == 0
    assert body["total_cents"] == 1999
