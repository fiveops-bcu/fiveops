import pytest

from tests.conftest import ADMIN, AGENT, login, make_user


@pytest.mark.parametrize("method,path", [
    ("get", "/customers"), ("post", "/customers"), ("get", "/tickets"),
    ("post", "/tickets"), ("get", "/tickets/1"), ("patch", "/tickets/1"),
    ("delete", "/tickets/1"), ("get", "/tickets/1/comments"),
    ("post", "/tickets/1/comments"), ("get", "/users"), ("post", "/users"),
    ("get", "/audit"), ("get", "/stats"), ("get", "/auth/me"),
])
def test_api_requires_login(anon, method, path):
    res = getattr(anon, method)(path, json={})
    assert res.status_code == 401
    assert res.get_json() == {"error": "authentication required"}


def test_login_and_me(anon):
    body = login(anon, AGENT)
    assert body["user"]["username"] == "agent1"
    assert body["user"]["role"] == "agent"
    assert "password_hash" not in body["user"]
    assert body["token"]
    assert anon.get("/auth/me").get_json()["username"] == "agent1"


@pytest.mark.parametrize("creds", [
    {"username": "agent1", "password": "wrong-password"},
    {"username": "nobody", "password": "whatever-123"},
    {},
])
def test_bad_login_rejected(anon, creds):
    res = anon.post("/auth/login", json=creds)
    assert res.status_code == 401
    assert res.get_json() == {"error": "invalid username or password"}
    assert anon.get("/auth/me").status_code == 401


def test_logout_ends_session(client):
    assert client.get("/auth/me").status_code == 200
    assert client.post("/auth/logout").get_json() == {"status": "logged out"}
    assert client.get("/auth/me").status_code == 401


def test_logout_when_anonymous(anon):
    assert anon.post("/auth/logout").status_code == 200


def test_bearer_token_auth(app, anon):
    token = login(app.test_client(), AGENT)["token"]
    headers = {"Authorization": f"Bearer {token}"}
    assert anon.get("/auth/me", headers=headers).status_code == 200
    bad = {"Authorization": "Bearer not-a-token"}
    assert anon.get("/auth/me", headers=bad).status_code == 401
    basic = {"Authorization": "Basic abc"}
    assert anon.get("/auth/me", headers=basic).status_code == 401


def test_expired_token_rejected(app, anon, monkeypatch):
    import app.auth as auth

    token = login(app.test_client(), AGENT)["token"]
    monkeypatch.setattr(auth, "TOKEN_MAX_AGE", -1)
    headers = {"Authorization": f"Bearer {token}"}
    assert anon.get("/auth/me", headers=headers).status_code == 401


def test_admin_seeded_from_config(admin):
    me = admin.get("/auth/me").get_json()
    assert me["username"] == ADMIN["username"]
    assert me["role"] == "admin"


def test_seed_is_idempotent(app):
    from app.auth import seed_admin
    from app.models import User

    seed_admin(app)
    assert User.query.filter_by(username="admin").count() == 1


def test_seed_skips_weak_password(app):
    from app.auth import seed_admin
    from app.models import User

    app.config["FIVEOPS_ADMIN_USERNAME"] = "boss"
    app.config["FIVEOPS_ADMIN_PASSWORD"] = "short"
    seed_admin(app)
    assert User.query.filter_by(username="boss").first() is None


def test_seed_needs_both_settings(app):
    from app.auth import seed_admin
    from app.models import User

    app.config["FIVEOPS_ADMIN_USERNAME"] = "boss"
    app.config["FIVEOPS_ADMIN_PASSWORD"] = None
    seed_admin(app)
    assert User.query.filter_by(username="boss").first() is None


def test_passwords_are_hashed(app):
    from app.models import User

    user = User.query.filter_by(username="agent1").first()
    assert user.password_hash != AGENT["password"]
    assert user.password_hash.startswith(("scrypt:", "pbkdf2:"))


def test_agent_cannot_use_admin_endpoints(client):
    assert client.get("/audit").status_code == 403
    body = {"username": "x-user", "password": "password-123"}
    assert client.post("/users", json=body).status_code == 403
    assert client.patch("/users/1", json={"role": "admin"}).status_code == 403
    assert client.delete("/tickets/1").status_code == 403


def test_admin_creates_user_who_can_login(admin, anon):
    body = {"username": "aissatou", "password": "temp-pass-123",
            "role": "agent"}
    res = admin.post("/users", json=body)
    assert res.status_code == 201
    assert res.get_json()["role"] == "agent"
    assert admin.post("/users", json=body).status_code == 409
    login(anon, {"username": "aissatou", "password": "temp-pass-123"})
    names = [u["username"] for u in admin.get("/users").get_json()]
    assert "aissatou" in names


@pytest.mark.parametrize("body", [
    {"username": "ab", "password": "password-123"},
    {"username": "bad name", "password": "password-123"},
    {"username": "okname", "password": "short"},
    {"username": "okname", "password": "password-123", "role": "root"},
])
def test_user_validation(admin, body):
    assert admin.post("/users", json=body).status_code == 400


def test_admin_updates_user(admin, anon, app):
    from app.models import User

    uid = User.query.filter_by(username="agent1").first().id
    res = admin.patch(f"/users/{uid}", json={"role": "admin"})
    assert res.get_json()["role"] == "admin"
    res = admin.patch(f"/users/{uid}", json={"password": "new-pass-456"})
    assert res.status_code == 200
    login(anon, {"username": "agent1", "password": "new-pass-456"})
    res = admin.patch(f"/users/{uid}", json={"active": False})
    assert res.get_json()["active"] is False
    # A deactivated account loses its session and cannot sign in again
    assert anon.get("/auth/me").status_code == 401
    again = anon.post("/auth/login",
                      json={"username": "agent1", "password": "new-pass-456"})
    assert again.status_code == 401


def test_admin_update_validation(admin):
    from app.models import User

    me = User.query.filter_by(username="admin").first().id
    agent = User.query.filter_by(username="agent1").first().id
    assert admin.patch("/users/999", json={"role": "agent"}).status_code == 404
    assert admin.patch(f"/users/{agent}", json={}).status_code == 400
    assert admin.patch(f"/users/{agent}",
                       json={"role": "root"}).status_code == 400
    assert admin.patch(f"/users/{agent}",
                       json={"active": "no"}).status_code == 400
    assert admin.patch(f"/users/{agent}",
                       json={"password": "short"}).status_code == 400
    res = admin.patch(f"/users/{me}", json={"active": False})
    assert res.status_code == 400


def test_audit_log_records_actions(admin, client, customer_id):
    client.post("/tickets", json={"customer_id": customer_id,
                                  "subject": "Printer"})
    client.post("/auth/login", json={"username": "agent1", "password": "x"})
    events = admin.get("/audit").get_json()
    actions = [e["action"] for e in events]
    assert "customer.created" in actions
    assert "ticket.created" in actions
    assert "auth.login" in actions
    assert "auth.login_failed" in actions
    assert "user.seeded" in actions
    assert events[0]["id"] > events[-1]["id"]  # newest first
    assert len(admin.get("/audit?limit=2").get_json()) == 2
    assert admin.get("/audit?limit=abc").status_code == 400


def test_cli_create_user(app):
    from app.models import User

    runner = app.test_cli_runner()
    result = runner.invoke(args=["create-user", "fadumo", "--role", "admin",
                                 "--password", "cli-pass-123"])
    assert result.exit_code == 0, result.output
    assert User.query.filter_by(username="fadumo").first().role == "admin"
    again = runner.invoke(args=["create-user", "fadumo",
                                "--password", "cli-pass-123"])
    assert again.exit_code != 0
    weak = runner.invoke(args=["create-user", "weakling",
                               "--password", "short"])
    assert weak.exit_code != 0


def test_inactive_user_record(app):
    from app import db

    user = make_user("leaver", "leaver-pass-1")
    user.active = False
    db.session.commit()
    res = app.test_client().post(
        "/auth/login", json={"username": "leaver", "password": "leaver-pass-1"})
    assert res.status_code == 401
