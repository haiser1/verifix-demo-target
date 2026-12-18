from fastapi.testclient import TestClient


def test_inventory_check_rejects_empty_items(monkeypatch):
    monkeypatch.setenv("SENTRY_DSN", "")

    from app.main import app

    with TestClient(app, raise_server_exceptions=False) as client:
        response = client.post(
            "/api/inventory/check",
            json={"items": []},
        )

    assert response.status_code == 422
