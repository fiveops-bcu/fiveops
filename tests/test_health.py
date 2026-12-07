def test_health_returns_ok(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_version_defaults_to_dev(client):
    assert client.get("/version").get_json() == {"version": "dev"}


def test_health_reports_database_down(client, monkeypatch):
    from app import db

    def broken(*args, **kwargs):
        raise RuntimeError("db gone")

    monkeypatch.setattr(db.session, "execute", broken)
    res = client.get("/health")
    assert res.status_code == 503
    assert res.get_json()["database"] == "down"


def test_app_starts_when_database_is_unreachable():
    from app import create_app, db

    # Port 1 is unused, so the connection fails immediately
    config = {
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI":
            "postgresql+psycopg://nobody:wrong@127.0.0.1:1/none",
    }
    app = create_app(config)
    res = app.test_client().get("/health")
    assert res.status_code == 503
    assert res.get_json() == {"status": "error", "database": "down"}
    with app.app_context():
        db.session.remove()
        db.engine.dispose()


def test_unknown_path_returns_json_404(client):
    res = client.get("/nonexistent")
    assert res.status_code == 404
    assert res.content_type.startswith("application/json")
    assert res.get_json() == {"error": "not found"}


def test_wrong_method_returns_json_405(client):
    # /health only answers GET
    res = client.post("/health")
    assert res.status_code == 405
    assert res.content_type.startswith("application/json")
    assert res.get_json() == {"error": "method not allowed"}


def test_dashboard_page(client):
    res = client.get("/staff/dashboard")
    assert res.status_code == 200
    assert res.content_type.startswith("text/html")
    assert b"FiveOps" in res.data or b"FIVEOPS" in res.data
    assert b"Evolving Ltd" in res.data
    assert b"agent1" in res.data
    assert b"Administration" not in res.data  # agents see no admin panel


def test_dashboard_shows_admin_panel_to_admin(admin):
    res = admin.get("/staff/dashboard")
    assert res.status_code == 200
    assert b"Administration" in res.data


def test_dashboard_redirects_anonymous_to_login(anon):
    res = anon.get("/staff/dashboard")
    assert res.status_code == 302
    assert res.headers["Location"].endswith("/login")
    page = anon.get("/login")
    assert page.status_code == 200
    assert b"Sign in" in page.data and b"Evolving Ltd" in page.data


def test_login_page_redirects_signed_in_user(client):
    res = client.get("/login")
    assert res.status_code == 302


def test_public_endpoints_need_no_login(anon):
    # Prometheus, Docker healthchecks and the Ansible smoke test call these
    assert anon.get("/health").status_code == 200
    assert anon.get("/version").status_code == 200


def test_http_exception_returns_json():
    from flask import abort

    from app import create_app, db
    from tests.conftest import TEST_CONFIG

    app = create_app(TEST_CONFIG)

    @app.get("/__teapot")
    def teapot():
        abort(418)

    res = app.test_client().get("/__teapot")
    assert res.status_code == 418
    assert res.content_type.startswith("application/json")
    body = res.get_json()
    assert "error" in body
    assert body["error"]
    with app.app_context():
        db.session.remove()
        db.drop_all()
        db.engine.dispose()



def test_welcome_is_public_and_staff_shortcut_is_role_aware(anon, client):
    for browser in (anon, client):
        landing = browser.get("/")
        assert landing.status_code == 200
        assert b"Customer portal" in landing.data and b"Staff desk" in landing.data
        assert b"Administration" not in landing.data and b"agent1" not in landing.data
        assert b'href="/staff"' in landing.data and b'href="/customer/"' in landing.data
    for route in ("/staff", "/staff/"):
        assert anon.get(route).headers["Location"] == "/staff/login"
        assert client.get(route).headers["Location"] == "/staff/dashboard"
    assert anon.get("/staff/login").status_code == 200
    assert client.get("/staff/login").headers["Location"] == "/staff/dashboard"
