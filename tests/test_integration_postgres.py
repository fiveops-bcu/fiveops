import os
import uuid

import pytest

from app import create_app, db

URL = os.environ.get("TEST_DATABASE_URL")
pytestmark = pytest.mark.skipif(
    not URL, reason="needs PostgreSQL (runs in Jenkins)")


def test_ticket_round_trip_on_postgres():
    suffix = uuid.uuid4().hex[:8]
    config = {
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": URL,
        "SECRET_KEY": "test-only-secret",
        "FIVEOPS_ADMIN_USERNAME": f"admin_{suffix}",
        "FIVEOPS_ADMIN_PASSWORD": "pg-admin-pass-123",
    }
    app = create_app(config)
    try:
        client = app.test_client()
        login = {"username": f"admin_{suffix}",
                 "password": "pg-admin-pass-123"}
        assert client.post("/auth/login", json=login).status_code == 200
        customer = {"name": "Int", "email": f"{suffix}@example.com"}
        cid = client.post("/customers", json=customer).get_json()["id"]
        ticket = {"customer_id": cid, "subject": f"DB test {suffix}",
                  "priority": "high"}
        tid = client.post("/tickets", json=ticket).get_json()["id"]
        res = client.patch(f"/tickets/{tid}", json={"status": "closed"})
        assert res.status_code == 200
        assert "created_at" in res.get_json()
        res = client.post(f"/tickets/{tid}/comments", json={"body": "done"})
        assert res.status_code == 201
        found = client.get(f"/tickets?q={suffix}").get_json()
        assert [t["id"] for t in found] == [tid]  # ILIKE works on PostgreSQL
        detail = client.get(f"/tickets/{tid}").get_json()
        assert detail["priority"] == "high"
        assert len(detail["comments"]) == 1
        assert client.get("/audit").status_code == 200
    finally:
        with app.app_context():
            db.session.remove()
            db.engine.dispose()
