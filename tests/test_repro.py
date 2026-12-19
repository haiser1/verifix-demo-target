from fastapi.testclient import TestClient

from app.main import app


def test_missing_order_total_returns_not_found():
    client = TestClient(app)

    response = client.get(
        "/api/orders/jkkhjk/total",
        params={"currency": "USD"},
    )

    assert response.status_code == 404


def test_seeded_order_total_still_works():
    client = TestClient(app)

    response = client.get(
        "/api/orders/ord_1001/total",
        params={"currency": "USD"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["order_id"] == "ord_1001"
    assert body["amount_cents"] == 3998
    assert body["currency"] == "USD"
from app.models import OrderDraft, OrderItem
from app.orders import create_order


def test_create_order_without_promo():
    request = OrderDraft(
        customer_id="cust_42",
        items=[OrderItem(sku="SKU-001", quantity=1, unit_price_cents=1000)],
    )
    result = create_order(request)
    assert result.promo_code == ""
