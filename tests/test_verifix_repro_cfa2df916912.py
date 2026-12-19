from app.customers import get_customer_contact


def test_customer_contact_handles_missing_stored_email():
    contact = get_customer_contact("cust_77")

    assert contact.customer_id == "cust_77"
    assert isinstance(contact.email, str)
