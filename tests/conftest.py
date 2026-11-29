import pytest

from app import create_app, db

TEST_CONFIG = {
    "TESTING": True,
    "SQLALCHEMY_DATABASE_URI": "sqlite://",
    "SECRET_KEY": "test-only-secret",
    "FIVEOPS_ADMIN_USERNAME": "admin",
    "FIVEOPS_ADMIN_PASSWORD": "admin-pass-123",
}
AGENT = {"username": "agent1", "password": "agent-pass-123"}
ADMIN = {"username": "admin", "password": "admin-pass-123"}


def make_user(username, password, role="agent"):
    from app.auth import create_user
    user = create_user(username, password, role)
    db.session.commit()
    return user


def login(client, creds):
    res = client.post("/auth/login", json=creds)
    assert res.status_code == 200, res.get_json()
    return res.get_json()


@pytest.fixture
def app():
    app = create_app(TEST_CONFIG)
    with app.app_context():
        make_user(AGENT["username"], AGENT["password"])
        yield app
        db.session.remove()
        db.drop_all()
        db.engine.dispose()


@pytest.fixture
def anon(app):
    """A client that has not signed in."""
    return app.test_client()


@pytest.fixture
def client(app):
    """A client signed in as an agent (session cookie)."""
    test_client = app.test_client()
    login(test_client, AGENT)
    return test_client


@pytest.fixture
def admin(app):
    """A client signed in as the seeded admin."""
    test_client = app.test_client()
    login(test_client, ADMIN)
    return test_client


@pytest.fixture
def customer_id(client):
    body = {"name": "Ada", "email": "ada@example.com"}
    return client.post("/customers", json=body).get_json()["id"]
