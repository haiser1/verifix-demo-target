from app.models import OrderDraft, OrderItem
from app.orders import create_order
from app.shipping import quote_shipping


def test_create_order_without_promo():
    request = OrderDraft(
        customer_id="cust_42",
        items=[OrderItem(sku="SKU-001", quantity=1, unit_price_cents=1000)],
    )
    result = create_order(request)
    assert result.promo_code == ""


def test_quote_shipping_supports_apac_below_free_shipping_threshold():
    quote = quote_shipping(subtotal_cents=1000, zone="APAC")

    assert quote.zone == "APAC"
    assert quote.subtotal_cents == 1000
    assert quote.shipping_cents == 1200


def test_quote_shipping_at_or_above_free_shipping_threshold_is_free():
    for subtotal_cents in (5000, 5001):
        quote = quote_shipping(subtotal_cents=subtotal_cents, zone="APAC")

        assert quote.shipping_cents == 0
