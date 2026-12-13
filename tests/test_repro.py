import pytest
from app.models import OrderDraft, OrderItem
from app.orders import create_order


def test_create_order_without_promo_raises_typeerror():
    """Reproduce the TypeError when creating an order without a promo code."""
    request = OrderDraft(
        customer_id="cust_123",
        items=[OrderItem(sku="SKU001", quantity=2, unit_price_cents=1000)],
        # promo is None by default
        currency="USD",
    )
    # This should fail with TypeError: 'NoneType' object is not subscriptable
    create_order(request)
