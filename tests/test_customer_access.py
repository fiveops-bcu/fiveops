import re

from app import db
from app.customer_portal import CustomerAccessRequest, CustomerLogin
from app.models import Customer


def csrf(page):
    return re.search(r'name="csrf" value="([^"]+)"', page.get_data(as_text=True))[1]


def submit(browser, email="new@example.test", name="New Customer", **overrides):
    return browser.post("/customer/request-access", data={
        "csrf": csrf(browser.get("/customer/request-access")),
        "email": email, "name": name, **overrides,
    })


def decide(admin, entry, decision="approve", **overrides):
    return admin.post(f"/customer/staff/access-requests/{entry}", data={
        "csrf": csrf(admin.get("/customer/staff/access-requests")),
        "decision": decision, **overrides,
    })


def test_customer_requests_and_signs_in_only_after_admin_approval(app, admin, client, anon):
    assert b"Request a customer account" in anon.get("/customer/login").data
    assert b"Review customer access requests" in admin.get("/staff/dashboard").data
    assert b"Review customer access requests" not in client.get("/staff/dashboard").data
    assert submit(anon, csrf="invalid").status_code == 400
    assert submit(anon, email="invalid").status_code == 400
    received = submit(anon, email="new@Example.Test")
    assert received.status_code == 303
    assert submit(anon).headers["Location"] == received.headers["Location"]
    assert b"No account has been activated automatically" in anon.get(received.headers["Location"]).data
    assert CustomerAccessRequest.query.count() == 1
    assert CustomerLogin.query.count() == Customer.query.count() == 0

    item = CustomerAccessRequest.query.one()
    entry = item.id
    assert anon.get("/customer/staff/access-requests").status_code == 401
    assert client.get("/customer/staff/access-requests").status_code == 403
    assert client.post(f"/customer/staff/access-requests/{entry}").status_code == 403
    assert decide(admin, entry).status_code == 400
    assert decide(admin, entry, verified="yes", csrf="invalid").status_code == 400

    approved = decide(admin, entry, verified="yes")
    assert approved.status_code == 200
    assert approved.headers["Cache-Control"] == "no-store"
    content = approved.get_data(as_text=True)
    username, password = re.findall(r"<dd><code>([^<]+)</code></dd>", content)
    assert item.state == "approved"
    assert CustomerLogin.query.one().password_hash != password
    assert password not in admin.get("/customer/staff/access-requests").get_data(as_text=True)
    with admin.session_transaction() as session:
        stale_token = session["access_review_csrf"]
    assert admin.post(f"/customer/staff/access-requests/{entry}", data={
        "csrf": stale_token, "decision": "approve", "verified": "yes",
    }).status_code == 409
    signed_in = anon.post("/customer/login", data={
        "username": username, "password": password, "csrf": csrf(anon.get("/customer/login")),
    }, follow_redirects=True)
    assert signed_in.status_code == 200 and b"New Customer" in signed_in.data
    assert anon.get("/tickets").status_code == 401


def test_existing_customer_link_and_decline(app, admin, anon):
    customer = Customer(name="Existing customer", email="existing@example.test")
    db.session.add(customer)
    db.session.commit()
    existing_id = customer.id
    assert submit(anon, "existing@example.test").status_code == 303
    assert submit(anon, "decline@example.test").status_code == 303
    existing = CustomerAccessRequest.query.filter_by(email=customer.email).one()
    declined = CustomerAccessRequest.query.filter_by(email="decline@example.test").one()
    assert decide(admin, declined.id, decision="decline").status_code == 303
    assert declined.state == "declined"
    assert Customer.query.count() == 1
    assert CustomerLogin.query.count() == 0
    assert decide(admin, existing.id, verified="yes").status_code == 200
    assert CustomerLogin.query.one().customer_id == existing_id
    assert Customer.query.count() == 1
