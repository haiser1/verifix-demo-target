from app.models import OrderDraft, OrderItem
from app.orders import create_order


def test_create_order_without_promo():
    request = OrderDraft(
        customer_id="cust_42",
        items=[OrderItem(sku="SKU-001", quantity=1, unit_price_cents=1000)],
    )
    result = create_order(request)
    assert result.promo_code == ""
