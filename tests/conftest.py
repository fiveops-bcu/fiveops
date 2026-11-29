import pytest

from app import create_app, db

TEST_CONFIG = {"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite://"}


@pytest.fixture
def client():
    app = create_app(TEST_CONFIG)
    with app.app_context():
        yield app.test_client()
        db.session.remove()
        db.drop_all()
        db.engine.dispose()


@pytest.fixture
def customer_id(client):
    body = {"name": "Ada", "email": "ada@example.com"}
    return client.post("/customers", json=body).get_json()["id"]
