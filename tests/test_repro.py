from fastapi.testclient import TestClient

from app.main import app


def test_unknown_customer_contact_returns_not_found() -> None:
    client = TestClient(app)

    response = client.get("/api/customers/jdks/contact")

    assert response.status_code == 404
