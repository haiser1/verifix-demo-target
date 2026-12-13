from app.models import OrderDraft, OrderItem
from app.orders import create_order


def test_create_order_without_promo_succeeds() -> None:
    request = OrderDraft(
        customer_id="cust_123",
        items=[OrderItem(sku="SKU001", quantity=2, unit_price_cents=1000)],
        currency="USD",
    )

    result = create_order(request)

    assert result.promo_code == ""
    assert result.discount_cents == 0
    assert result.total_cents == 2000


def test_create_order_with_empty_promo_succeeds() -> None:
    request = OrderDraft(
        customer_id="cust_123",
        items=[OrderItem(sku="SKU001", quantity=2, unit_price_cents=1000)],
        promo={},
        currency="USD",
    )

    result = create_order(request)

    assert result.promo_code == ""
    assert result.discount_cents == 0
    assert result.total_cents == 2000
