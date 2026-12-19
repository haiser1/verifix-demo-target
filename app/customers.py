from typing import Any

from app.models import CustomerContact

_CUSTOMERS: dict[str, dict[str, Any]] = {
    "cust_42": {"email": "alice.customer@example.com"},
    "cust_77": {"email": None},
}


def get_customer_contact(customer_id: str) -> CustomerContact:
    profile = _CUSTOMERS[customer_id]
    stored_email = profile.get("email")
    email = stored_email.lower() if isinstance(stored_email, str) else ""
    return CustomerContact(customer_id=customer_id, email=email)
