import re

import pytest

from app.customer_portal import CustomerReport
from app.models import AuditEvent

PASSWORD = "fictional-customer-password"


def csrf(page):
    return re.search(r'name="csrf" value="([^"]+)"', page.get_data(as_text=True))[1]


def sign_in(app, admin, suffix):
    username = f"customer.{suffix}"
    cid = admin.post("/customers", json={
        "name": f"Customer {suffix}", "email": f"{suffix}@example.test",
    }).get_json()["id"]
    assert admin.post("/customer/accounts", json={
        "customer_id": cid, "username": username, "password": PASSWORD,
    }).status_code == 201
    customer = app.test_client()
    page = customer.get("/customer/login")
    response = customer.post("/customer/login", data={
        "username": username, "password": PASSWORD, "csrf": csrf(page),
    })
    assert response.status_code == 303
    return customer, cid


def report(customer, **fields):
    return customer.post("/customer/tickets/new", data={
        "csrf": csrf(customer.get("/customer/tickets/new")),
        "subject": "Cannot print",
        "description": "Printer paused <script>alert(1)</script>",
        **fields,
    })


def test_customer_reports_and_tracks_only_own_ticket(app, admin, client):
    jamie, jamie_id = sign_in(app, admin, "jamie")
    other, other_id = sign_in(app, admin, "other")
    assert b"Report an issue" in jamie.get("/customer/").data
    result = report(jamie, customer_id=other_id, status="closed", priority="urgent")
    assert result.status_code == 303
    detail = result.headers["Location"]
    tid = int(detail.rsplit("/", 1)[1])
    opened = jamie.get(detail)
    assert opened.status_code == 200
    assert opened.headers["Cache-Control"] == "no-store"
    assert b"Report submitted" in opened.data
    assert b"&lt;script&gt;" in opened.data and b"<script>" not in opened.data
    assert b"Report submitted" not in jamie.get(detail).data
    assert other.get(detail).status_code == other.get("/customer/tickets/999").status_code == 404
    assert b"Cannot print" not in other.get("/customer/").data
    assert jamie.get("/tickets").status_code == 401

    staff = client.get(f"/tickets/{tid}").get_json()
    assert (staff["customer_id"], staff["status"], staff["priority"]) == (jamie_id, "open", "medium")
    assert staff["description"].startswith("Printer paused")
    assert AuditEvent.query.filter_by(action="customer.ticket_created", entity_id=jamie_id).count() == 1
    assert client.patch(f"/tickets/{tid}", json={
        "status": "closed", "description": "PRIVATE STAFF TEXT",
    }).status_code == 200
    assert client.post(f"/tickets/{tid}/comments", json={"body": "PRIVATE STAFF NOTE"}).status_code == 201
    updated = jamie.get(detail).data
    assert b"Closed" in updated and b"Printer paused" in updated
    assert b"PRIVATE STAFF" not in updated
    assert b"Cannot print" in jamie.get("/customer/?status=closed").data
    assert b"Cannot print" not in jamie.get("/customer/?status=open").data
    assert admin.delete(f"/tickets/{tid}").status_code == 204
    assert CustomerReport.query.count() == 0
    assert jamie.get(detail).status_code == 404


@pytest.mark.parametrize("fields", [{"subject": " "}, {"subject": "x" * 201},
                                    {"description": ""}, {"description": "x" * 5001}])
def test_invalid_reports_are_not_created(app, admin, fields):
    customer, _ = sign_in(app, admin, "validation")
    assert report(customer, **fields).status_code == 400
    assert CustomerReport.query.count() == 0


def test_login_csrf_and_submission_limit(app, admin, anon):
    assert anon.post("/customer/tickets/new", data={"subject": "Anon"}).status_code == 302
    customer, _ = sign_in(app, admin, "limited")
    other, _ = sign_in(app, admin, "independent")
    assert report(customer, csrf="invalid").status_code == 400
    for n in range(5):
        assert report(customer, subject=f"Report {n}").status_code == 303
    assert report(customer).status_code == 429
    assert report(other).status_code == 303



def test_two_way_messages_stay_separate_from_internal_notes(app, admin, client, anon):
    jamie, cid = sign_in(app, admin, "message-owner")
    other, _ = sign_in(app, admin, "message-other")
    tid = client.post("/tickets", json={"subject": "A sample ticket", "customer_id": cid}).get_json()["id"]
    detail = f"/customer/tickets/{tid}"
    thread_url = f"/customer/staff/tickets/{tid}/messages"
    page = jamie.get(detail)
    assert f"Ticket reference: #{tid}".encode() in page.data
    assert b"Write to support" in page.data and b"Send message" in page.data
    assert b"Customer conversation" in client.get("/staff/dashboard").data
    assert anon.get(thread_url).status_code == 401
    assert jamie.post(thread_url, json={"body": "Not a staff member"}).status_code == 401
    assert other.post(detail, data={"message": "Cannot reply here"}).status_code == 404
    assert jamie.post(detail, data={"csrf": "invalid", "message": "Missing CSRF"}).status_code == 400
    assert jamie.post(detail, data={"csrf": csrf(page), "message": " "}).status_code == 400
    res = jamie.post(detail, data={
        "csrf": csrf(page), "message": "It still happens <em>today</em>", "sender": "support",
    })
    assert res.status_code == 303 and res.headers["Location"].endswith("#messages")
    assert [m["sender"] for m in client.get(thread_url).get_json()] == ["customer"]
    assert client.post(thread_url, data={"body": "Not JSON"}).status_code == 415
    assert client.post(thread_url, json={"body": "Thanks, we are checking."}).status_code == 201
    assert client.post(f"/tickets/{tid}/comments", json={"body": "PRIVATE INTERNAL NOTE"}).status_code == 201
    html = jamie.get(detail).data
    assert b"Thanks, we are checking." in html and b"&lt;em&gt;today&lt;/em&gt;" in html
    assert b"PRIVATE INTERNAL NOTE" not in html
    assert other.get(detail).status_code == 404
    assert [m["sender"] for m in client.get(thread_url).get_json()] == ["customer", "support"]
    assert admin.delete(f"/tickets/{tid}").status_code == 204
    assert client.get(thread_url).status_code == 404
    from app.customer_portal import TicketMessage
    assert TicketMessage.query.count() == 0



def test_customer_inbox_search_counts_and_activity(app, admin, client):
    from urllib.parse import urlencode
    from app import db
    from app.models import Ticket

    jamie, cid = sign_in(app, admin, "inbox-owner")
    other, other_id = sign_in(app, admin, "inbox-other")
    rows = [Ticket(customer_id=cid, subject=f"Printer {i:02}") for i in range(22)]
    db.session.add_all(rows + [
        Ticket(customer_id=cid, subject="200% complete", status="closed"),
        Ticket(customer_id=other_id, subject="Other customer's secret"),
    ])
    db.session.commit()
    earliest = rows[0].id
    assert client.post(f"/customer/staff/tickets/{earliest}/messages",
                       json={"body": "Private to this account"}).status_code == 201

    page = jamie.get("/customer/").get_data(as_text=True)
    assert "Support replied" in page and "Latest activity:" in page
    assert "Private to this account" not in page and "Other customer" not in page
    assert page.index("Printer 00") < page.index("Printer 21")
    assert "<strong>22</strong>Open" in page and "<strong>1</strong>Closed" in page
    assert "Next page" in page
    second = jamie.get("/customer/?p=2").get_data(as_text=True)
    assert "Previous page" in second and "Next page" not in second
    assert "Printer 00" not in second

    def search(**args):
        return jamie.get("/customer/?" + urlencode(args)).get_data(as_text=True)

    assert "Printer 00" in search(q=f"#{earliest}")
    assert "Printer 21" in search(q="PRINTER 21")
    assert "200% complete" in search(q="%", status="closed")
    assert "No tickets match your search." in search(q="%", status="open")
    assert "No tickets match your search." in search(q="Other customer")
    assert b"Support replied" not in other.get("/customer/").data
    assert b"Find a ticket" not in app.test_client().get("/customer/", follow_redirects=True).data

    detail = jamie.get(f"/customer/tickets/{earliest}")
    response = jamie.post(f"/customer/tickets/{earliest}",
                          data={"csrf": csrf(detail), "message": "Thanks, that helps."})
    assert response.status_code == 303
    assert "Last message from you" in search(q=f"#{earliest}")
    assert "Support replied" not in search(q=f"#{earliest}")
