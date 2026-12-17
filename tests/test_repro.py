from app.models import OrderDraft
from app.orders import create_order


def test_create_order_without_promo_applies_no_discount():
    draft = OrderDraft(
        customer_id="cust_42",
        items=[
            {
                "sku": "sku_1",
                "quantity": 2,
                "unit_price_cents": 1250,
            }
        ],
    )

    result = create_order(draft)

    assert result.subtotal_cents == 2500
    assert result.discount_cents == 0
    assert result.total_cents == 2500
