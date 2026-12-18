import pytest
from app.billing import convert_total


def test_convert_total_non_usd_currency():
    """Test currency conversion for non-USD currencies.
    
    This test exercises the convert_total function with EUR currency,
    which triggers the Decimal * float multiplication bug.
    """
    # Use a valid amount in cents and a non-USD currency
    result = convert_total(10000, "EUR")  # 10000 cents = 100 EUR
    
    # Verify the result structure
    assert "amount_cents" in result
    assert "currency" in result
    assert result["currency"] == "EUR"
    assert isinstance(result["amount_cents"], int)
    assert result["amount_cents"] > 0
