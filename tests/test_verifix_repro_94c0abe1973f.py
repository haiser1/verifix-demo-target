from app.shipping import quote_shipping


def test_quote_shipping_for_apac_below_free_shipping_threshold():
    quote = quote_shipping(subtotal_cents=1000, zone="APAC")

    assert quote.zone == "APAC"
    assert quote.subtotal_cents == 1000
    assert quote.shipping_cents > 0
