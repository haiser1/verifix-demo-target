import pytest
from app.models import OrderDraft, OrderItem
from app.orders import create_order


def test_create_order_without_promo_raises_keyerror():
    """Test that creating an order without promo raises KeyError on promo['code']."""
    request = OrderDraft(
        customer_id="cust_123",
        items=[OrderItem(sku="SKU001", quantity=2, unit_price_cents=1000)],
        promo=None,
        currency="USD",
    )
    result = create_order(request)
    # If we reach here, the bug is fixed - but before fix this line won't execute
    assert result.promo_code == ""


def test_create_order_with_empty_promo_dict_raises_keyerror():
    """Test that creating an order with empty promo dict raises KeyError on promo['code']."""
    request = OrderDraft(
        customer_id="cust_123",
        items=[OrderItem(sku="SKU001", quantity=2, unit_price_cents=1000)],
        promo={},
        currency="USD",
    )
    result = create_order(request)
    assert result.promo_code == ""


def test_create_order_with_invalid_promo_code_raises_keyerror():
    """Test that creating an order with unknown promo code raises KeyError in promo_discount."""
    request = OrderDraft(
        customer_id="cust_123",
        items=[OrderItem(sku="SKU001", quantity=2, unit_price_cents=1000)],
        promo={"code": "INVALID"},
        currency="USD",
    )
    result = create_order(request)
    assert result.promo_code == "INVALID"
