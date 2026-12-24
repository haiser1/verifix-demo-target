from app.models import OrderDraft, OrderItem
from app.orders import create_order


def test_create_order_without_promo():
    request = OrderDraft(
        customer_id="cust_42",
        items=[OrderItem(sku="SKU-001", quantity=1, unit_price_cents=1000)],
    )
    result = create_order(request)
    assert result.promo_code == ""


def test_create_order_with_promo_missing_code():
    request = OrderDraft(
        customer_id="cust_42",
        items=[OrderItem(sku="SKU-001", quantity=1, unit_price_cents=1000)],
        promo={},
        currency="USD",
    )

    result = create_order(request)

    assert result.promo_code == ""
    assert result.discount_cents == 0
    assert result.total_cents == 1000
