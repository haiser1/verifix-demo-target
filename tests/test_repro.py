"""Regression test for creating an order without a promo code.

``OrderDraft.promo`` is explicitly optional (``dict[str, str] | None = None``),
but ``app.orders.create_order`` subscripted ``request.promo`` unconditionally,
so a valid no-promo request crashed with
``TypeError: 'NoneType' object is not subscriptable``.
"""

from app.models import OrderDraft, OrderItem
from app.orders import create_order


def test_create_order_without_promo_succeeds_with_no_discount():
    draft = OrderDraft(
        customer_id="cust_42",
        items=[OrderItem(sku="sku_1", quantity=2, unit_price_cents=1500)],
        promo=None,
        currency="USD",
    )

    result = create_order(draft)

    assert result.customer_id == "cust_42"
    assert result.currency == "USD"
    assert result.subtotal_cents == 3000
    assert result.discount_cents == 0
    assert result.total_cents == 3000
    assert result.order_id.startswith("ord_")


def test_create_order_with_promo_still_applies_discount():
    draft = OrderDraft(
        customer_id="cust_42",
        items=[OrderItem(sku="sku_1", quantity=2, unit_price_cents=1500)],
        promo={"code": "SAVE10"},
        currency="USD",
    )

    result = create_order(draft)

    assert result.subtotal_cents == 3000
    assert result.discount_cents == 300
    assert result.total_cents == 2700
    assert result.promo_code == "SAVE10"
