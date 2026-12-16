from app.billing import convert_total


def test_convert_total_for_non_usd_currency():
    converted = convert_total(10_000, "EUR")

    assert converted == {"amount_cents": 8_924, "currency": "EUR"}
