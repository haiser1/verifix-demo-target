import pytest
from pydantic import ValidationError

from app.models import RefundQuoteRequest
from app.refunds import quote_refund


def test_refund_quote_rejects_zero_installments():
    with pytest.raises(ValidationError):
        request = RefundQuoteRequest(
            order_id="order-123",
            amount_cents=10_000,
            installments=0,
        )
        quote_refund(request)
