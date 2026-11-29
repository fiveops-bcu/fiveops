import pytest


def new_ticket(client, customer_id, subject="Login broken"):
    body = {"customer_id": customer_id, "subject": subject}
    return client.post("/tickets", json=body)


def test_create_customer(client):
    body = {"name": "Sam", "email": "SAM@Example.com"}
    res = client.post("/customers", json=body)
    assert res.status_code == 201
    assert res.get_json()["email"] == "sam@example.com"


@pytest.mark.parametrize("body", [
    {}, {"name": "Sam"}, {"name": "Sam", "email": "not-an-email"}])
def test_customer_needs_name_and_valid_email(client, body):
    assert client.post("/customers", json=body).status_code == 400


def test_duplicate_email_rejected(client, customer_id):
    body = {"name": "Ada 2", "email": "ada@example.com"}
    assert client.post("/customers", json=body).status_code == 409


def test_create_and_list_ticket(client, customer_id):
    res = new_ticket(client, customer_id)
    assert res.status_code == 201
    assert res.get_json()["status"] == "open"
    listed = client.get("/tickets?status=open").get_json()
    assert [t["subject"] for t in listed] == ["Login broken"]


def test_ticket_for_unknown_customer(client):
    assert new_ticket(client, 999).status_code == 404


def test_ticket_needs_subject(client, customer_id):
    assert new_ticket(client, customer_id, "  ").status_code == 400


def test_update_status(client, customer_id):
    tid = new_ticket(client, customer_id).get_json()["id"]
    closed = client.patch(f"/tickets/{tid}", json={"status": "closed"})
    assert closed.get_json()["status"] == "closed"
    bad = client.patch(f"/tickets/{tid}", json={"status": "lost"})
    assert bad.status_code == 400
    missing = client.patch("/tickets/999", json={"status": "closed"})
    assert missing.status_code == 404


def test_ticket_includes_iso_created_at(client, customer_id):
    from datetime import datetime, timezone

    res = new_ticket(client, customer_id)
    assert res.status_code == 201
    created = res.get_json()["created_at"]
    parsed = datetime.fromisoformat(created)
    assert parsed.tzinfo is not None
    assert abs((datetime.now(timezone.utc) - parsed).total_seconds()) < 10
    listed = client.get("/tickets").get_json()
    assert listed[0]["created_at"] == created



def test_list_customers_empty(client):
    res = client.get("/customers")
    assert res.status_code == 200
    assert res.get_json() == []


def test_list_customers(client, customer_id):
    res = client.get("/customers")
    assert res.status_code == 200
    assert res.get_json() == [
        {"id": customer_id, "name": "Ada", "email": "ada@example.com"}
    ]


def agent_id():
    from app.models import User
    return User.query.filter_by(username="agent1").first().id


def test_ticket_defaults(client, customer_id):
    t = new_ticket(client, customer_id).get_json()
    assert t["priority"] == "medium"
    assert t["assignee_id"] is None and t["assignee"] is None
    assert t["description"] is None
    assert t["updated_at"]


def test_create_ticket_with_priority_and_assignee(client, customer_id):
    body = {"customer_id": customer_id, "subject": "VPN down",
            "description": "Since 9am", "priority": "urgent",
            "assignee_id": agent_id()}
    res = client.post("/tickets", json=body)
    assert res.status_code == 201
    t = res.get_json()
    assert t["priority"] == "urgent"
    assert t["assignee"] == "agent1"
    assert t["description"] == "Since 9am"


@pytest.mark.parametrize("extra", [
    {"priority": "critical"}, {"assignee_id": 999}, {"assignee_id": "1"},
    {"customer_id": True}])
def test_create_ticket_validation(client, customer_id, extra):
    body = {"customer_id": customer_id, "subject": "X", **extra}
    assert client.post("/tickets", json=body).status_code == 400


def test_get_ticket_with_comments(client, customer_id):
    tid = new_ticket(client, customer_id).get_json()["id"]
    res = client.post(f"/tickets/{tid}/comments",
                      json={"body": "Called the customer"})
    assert res.status_code == 201
    assert res.get_json()["author"] == "agent1"
    detail = client.get(f"/tickets/{tid}").get_json()
    assert detail["subject"] == "Login broken"
    assert [c["body"] for c in detail["comments"]] == ["Called the customer"]
    listed = client.get(f"/tickets/{tid}/comments").get_json()
    assert len(listed) == 1


def test_comment_validation_and_missing_ticket(client, customer_id):
    tid = new_ticket(client, customer_id).get_json()["id"]
    assert client.post(f"/tickets/{tid}/comments",
                       json={"body": "  "}).status_code == 400
    assert client.post("/tickets/999/comments",
                       json={"body": "hi"}).status_code == 404
    assert client.get("/tickets/999/comments").status_code == 404
    assert client.get("/tickets/999").status_code == 404


def test_patch_priority_assignee_and_details(client, customer_id):
    tid = new_ticket(client, customer_id).get_json()["id"]
    res = client.patch(f"/tickets/{tid}",
                       json={"priority": "high", "assignee_id": agent_id()})
    assert res.status_code == 200
    t = res.get_json()
    assert t["priority"] == "high" and t["status"] == "open"
    assert t["assignee"] == "agent1"
    res = client.patch(f"/tickets/{tid}", json={"assignee_id": None})
    assert res.get_json()["assignee"] is None
    res = client.patch(f"/tickets/{tid}",
                       json={"subject": "New subject", "description": "More"})
    assert res.get_json()["subject"] == "New subject"
    assert res.get_json()["description"] == "More"


@pytest.mark.parametrize("body", [
    {}, {"priority": "critical"}, {"assignee_id": 999}, {"subject": " "}])
def test_patch_validation(client, customer_id, body):
    tid = new_ticket(client, customer_id).get_json()["id"]
    assert client.patch(f"/tickets/{tid}", json=body).status_code == 400


def test_filters_and_search(client, customer_id):
    client.post("/tickets", json={"customer_id": customer_id,
                                  "subject": "Printer jam",
                                  "priority": "low"})
    client.post("/tickets", json={"customer_id": customer_id,
                                  "subject": "Email bounce",
                                  "description": "printer queue too",
                                  "priority": "urgent",
                                  "assignee_id": agent_id()})

    def subjects(qs):
        return [t["subject"] for t in client.get("/tickets" + qs).get_json()]

    assert subjects("?priority=urgent") == ["Email bounce"]
    assert subjects("?q=PRINTER") == ["Printer jam", "Email bounce"]
    assert subjects("?assignee=me") == ["Email bounce"]
    assert subjects("?assignee=none") == ["Printer jam"]
    assert subjects(f"?assignee={agent_id()}") == ["Email bounce"]
    assert len(subjects(f"?customer_id={customer_id}")) == 2
    assert subjects("?customer_id=999") == []
    assert client.get("/tickets?customer_id=x").status_code == 400
    assert client.get("/tickets?assignee=bob").status_code == 400


def test_stats(client, customer_id):
    new_ticket(client, customer_id)
    client.post("/tickets", json={"customer_id": customer_id,
                                  "subject": "Mine", "priority": "high",
                                  "assignee_id": agent_id()})
    s = client.get("/stats").get_json()
    assert s["total"] == 2
    assert s["by_status"] == {"open": 2, "in_progress": 0, "closed": 0}
    assert s["by_priority"]["high"] == 1
    assert s["by_priority"]["medium"] == 1
    assert s["open_assigned_to_me"] == 1


def test_admin_deletes_ticket(admin, client, customer_id):
    tid = new_ticket(client, customer_id).get_json()["id"]
    client.post(f"/tickets/{tid}/comments", json={"body": "note"})
    assert admin.delete(f"/tickets/{tid}").status_code == 204
    assert client.get(f"/tickets/{tid}").status_code == 404
    assert admin.delete(f"/tickets/{tid}").status_code == 404


def test_schema_upgrade_adds_missing_columns():
    """An older database without the new ticket columns is upgraded."""
    from sqlalchemy import create_engine, inspect, text

    from app import create_app, db
    from tests.conftest import TEST_CONFIG

    import os
    import tempfile

    fd, path = tempfile.mkstemp(suffix=".db")
    os.close(fd)
    url = f"sqlite:///{path}"
    old = create_engine(url)
    with old.begin() as conn:
        conn.execute(text(
            "CREATE TABLE customer (id INTEGER PRIMARY KEY, name VARCHAR(120)"
            " NOT NULL, email VARCHAR(254) NOT NULL UNIQUE)"))
        conn.execute(text(
            "CREATE TABLE ticket (id INTEGER PRIMARY KEY, customer_id INTEGER"
            " NOT NULL, subject VARCHAR(200) NOT NULL, status VARCHAR(20)"
            " NOT NULL, created_at DATETIME)"))
        conn.execute(text("INSERT INTO customer VALUES (1, 'Old', 'o@x.io')"))
        conn.execute(text(
            "INSERT INTO ticket VALUES (1, 1, 'Legacy', 'open', NULL)"))
    old.dispose()
    try:
        app = create_app({**TEST_CONFIG, "SQLALCHEMY_DATABASE_URI": url})
        with app.app_context():
            cols = {c["name"] for c in inspect(db.engine).get_columns("ticket")}
            assert {"priority", "assignee_id", "description",
                    "updated_at"} <= cols
            c = app.test_client()
            c.post("/auth/login", json={"username": "admin",
                                        "password": "admin-pass-123"})
            legacy = c.get("/tickets/1").get_json()
            assert legacy["priority"] == "medium"
            db.session.remove()
            db.engine.dispose()
    finally:
        os.remove(path)


@pytest.mark.parametrize("path", [
    "/customers", "/tickets", "/tickets/1", "/tickets/1/comments"])
@pytest.mark.parametrize("body", [[1, 2], ["name"], "text", 42])
def test_non_object_json_body_is_rejected(client, customer_id, path, body):
    new_ticket(client, customer_id)
    send = client.patch if path == "/tickets/1" else client.post
    res = send(path, json=body)
    assert res.status_code == 400
    assert res.get_json() == {"error": "request body must be a JSON object"}


@pytest.mark.parametrize("path", ["/auth/login", "/users"])
def test_auth_endpoints_reject_json_lists(admin, path):
    res = admin.post(path, json=[{"username": "x"}])
    assert res.status_code == 400
    assert res.get_json()["error"] == "request body must be a JSON object"
