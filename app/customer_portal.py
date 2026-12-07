"""Separate customer support portal for the localhost demo."""
import re
from datetime import timedelta
from hmac import compare_digest
from secrets import token_urlsafe

from flask import Blueprint, abort, flash, jsonify, redirect, render_template, request, session, url_for
from sqlalchemy import false, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import aliased
from werkzeug.security import check_password_hash, generate_password_hash

from . import db
from .auth import USERNAME, audit, bad, json_body, login_required
from .models import AuditEvent, Customer, STATUSES, Ticket, iso, utcnow

bp = Blueprint("customer_portal", __name__, url_prefix="/customer")
_DUMMY = generate_password_hash(token_urlsafe(32))


class CustomerLogin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("customer.id"), nullable=False, unique=True)
    username = db.Column(db.String(64), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)


class CustomerAccessRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(254), nullable=False, unique=True)
    state = db.Column(db.String(10), nullable=False, default="pending")
    requested_at = db.Column(db.DateTime, default=utcnow, nullable=False, index=True)
    decided_at = db.Column(db.DateTime)


_ACCESS_EMAIL = re.compile(r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$")


@bp.route("/request-access", methods=["GET", "POST"])
def request_access():
    values = dict(page="request", csrf=csrf_token())
    if request.method == "GET":
        return render_template("customer_portal.html", **values)
    if request.content_length is not None and request.content_length > 16384:
        abort(413)
    check_csrf()
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    values.update(name=name[:120], email=email[:254])
    if not 1 <= len(name) <= 120 or len(email) > 254 or not _ACCESS_EMAIL.fullmatch(email):
        return render_template("customer_portal.html", **values,
                               error="Enter your name and a valid email address."), 400

    recent = CustomerAccessRequest.query.filter(
        CustomerAccessRequest.requested_at >= utcnow() - timedelta(minutes=10)
    ).count()
    if recent >= 20:
        return render_template("customer_portal.html", **values,
                               error="Too many requests were received. Please try again shortly."), 429
    if not CustomerAccessRequest.query.filter_by(email=email).first():
        db.session.add(CustomerAccessRequest(name=name, email=email))
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
    # Same response for new and previously submitted addresses.
    return redirect(url_for("customer_portal.access_received"), code=303)


@bp.get("/request-access/received")
def access_received():
    return render_template("customer_portal.html", page="request_received")


def review_queue(**extra):
    if "access_review_csrf" not in session:
        session["access_review_csrf"] = token_urlsafe(32)
    rows = CustomerAccessRequest.query.filter_by(state="pending").order_by(
        CustomerAccessRequest.id.asc()
    ).limit(100).all()
    return render_template("customer_access_review.html", items=rows,
                           csrf=session["access_review_csrf"], **extra)


@bp.get("/staff/access-requests")
@login_required("admin")
def review_access():
    return review_queue()


@bp.post("/staff/access-requests/<int:entry_id>")
@login_required("admin")
def decide_access(entry_id):
    if request.content_length is not None and request.content_length > 16384:
        abort(413)
    token = session.get("access_review_csrf", "")
    supplied = request.form.get("csrf", "")
    if not token or not compare_digest(token.encode(), supplied.encode()):
        abort(400, description="Reload the review queue and try again.")
    decision = request.form.get("decision")
    if decision not in ("approve", "decline"):
        return review_queue(error="Choose approve or decline."), 400
    if decision == "approve" and request.form.get("verified") != "yes":
        return review_queue(error="Verify the customer's identity and email before approval."), 400
    entry = db.session.get(CustomerAccessRequest, entry_id)
    if entry is None:
        abort(404)
    changed = CustomerAccessRequest.query.filter_by(id=entry_id, state="pending").update({
        "state": "approved" if decision == "approve" else "declined",
        "decided_at": utcnow(),
    })
    if not changed:
        db.session.rollback()
        return review_queue(error="That request has already been reviewed."), 409
    if decision == "decline":
        audit("customer.access_declined", "access_request", entry_id)
        db.session.commit()
        flash(f"Request #{entry_id} declined. No account was created.")
        return redirect(url_for("customer_portal.review_access"), code=303)

    issued_password = token_urlsafe(24)
    username = f"portal-{entry_id}-{token_urlsafe(6).lower()}"
    try:
        matches = Customer.query.filter(func.lower(Customer.email) == entry.email).limit(2).all()
        if len(matches) > 1:
            db.session.rollback()
            return review_queue(error="More than one customer record uses this email. Resolve the duplicate first."), 409
        customer = matches[0] if matches else None
        if customer is None:
            customer = Customer(name=entry.name, email=entry.email)
            db.session.add(customer)
            db.session.flush()
        if CustomerLogin.query.filter_by(customer_id=customer.id).first():
            db.session.rollback()
            return review_queue(error="This customer already has a portal login. No credentials were changed."), 409
        db.session.add(CustomerLogin(customer_id=customer.id, username=username,
                                    password_hash=generate_password_hash(issued_password)))
        audit("customer.access_approved", "access_request", entry_id)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return review_queue(error="An account changed during approval. Review the request again."), 409
    # Show the issued password only in this authenticated response, never in the URL,
    # session, audit log or email.
    return review_queue(issued=dict(username=username, password=issued_password, request_id=entry_id))


@bp.after_request
def no_store(response):
    response.headers["Cache-Control"] = "no-store"
    return response


def csrf_token():
    if "customer_csrf" not in session:
        session["customer_csrf"] = token_urlsafe(32)
    return session["customer_csrf"]


def check_csrf():
    expected = session.get("customer_csrf")
    supplied = request.form.get("csrf", "")
    if not expected or not compare_digest(expected.encode(), supplied.encode()):
        abort(400, description="Reload the customer page and try again.")


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("customer_portal.html", csrf=csrf_token())
    check_csrf()
    recent = AuditEvent.query.filter_by(action="customer.login_failed").filter(
        AuditEvent.created_at >= utcnow() - timedelta(minutes=5)
    ).count()
    if recent >= 10:
        return render_template("customer_portal.html", csrf=csrf_token(),
                               error="Too many attempts. Try again in a few minutes."), 429
    handle = request.form.get("username", "").strip().lower()
    password = request.form.get("password", "")
    account = CustomerLogin.query.filter_by(username=handle).first() if USERNAME.fullmatch(handle) else None
    okay = len(password) <= 128 and check_password_hash(account.password_hash if account else _DUMMY, password)
    if not account or not okay:
        audit("customer.login_failed", "customer_login", None)
        db.session.commit()
        return render_template("customer_portal.html", csrf=csrf_token(),
                               error="Username or password is incorrect."), 401
    session.clear()
    session["customer_login_id"] = account.id
    return redirect(url_for("customer_portal.tickets"), code=303)


class CustomerReport(db.Model):
    """Original customer submission, separate from staff-editable fields."""
    ticket_id = db.Column(db.Integer, db.ForeignKey("ticket.id"), primary_key=True)
    body = db.Column(db.Text, nullable=False)
    ticket = db.relationship("Ticket", backref=db.backref(
        "customer_report", uselist=False, cascade="all, delete-orphan"
    ))



class TicketMessage(db.Model):
    """Customer-visible messages only; internal Comment rows stay separate."""
    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(db.Integer, db.ForeignKey("ticket.id"), nullable=False, index=True)
    sender = db.Column(db.String(10), nullable=False)
    body = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    ticket = db.relationship("Ticket", backref=db.backref(
        "portal_messages", cascade="all, delete-orphan"
    ))

    def public_fields(self):
        return dict(sender=self.sender, body=self.body, created_at=iso(self.created_at))


def ticket_messages(ticket_id):
    rows = TicketMessage.query.filter_by(ticket_id=ticket_id).order_by(
        TicketMessage.id.desc()
    ).limit(100).all()
    return list(reversed(rows))


def get_customer():
    account_id = session.get("customer_login_id")
    account = db.session.get(CustomerLogin, account_id) if isinstance(account_id, int) else None
    return db.session.get(Customer, account.customer_id) if account else None


@bp.get("/")
def tickets():
    customer = get_customer()
    if customer is None:
        return redirect(url_for("customer_portal.login"))
    status = request.args.get("status", "")
    if status not in STATUSES:
        status = ""
    term = request.args.get("q", "").strip()[:100]
    page_no = request.args.get("p", 1, type=int)
    if not 1 <= page_no <= 10000:
        page_no = 1

    owned = Ticket.customer_id == customer.id
    counts = dict(db.session.query(Ticket.status, func.count(Ticket.id))
                  .filter(owned).group_by(Ticket.status).all())
    latest = aliased(TicketMessage)
    latest_id = (db.session.query(TicketMessage.id)
                 .filter(TicketMessage.ticket_id == Ticket.id)
                 .order_by(TicketMessage.id.desc()).limit(1)
                 .correlate(Ticket).scalar_subquery())
    activity_at = func.coalesce(latest.created_at, Ticket.created_at)
    query = db.session.query(
        Ticket.id, Ticket.subject, Ticket.status, latest.sender.label("last_sender"),
        activity_at.label("activity_at")
    ).outerjoin(latest, latest.id == latest_id).filter(owned)
    if status:
        query = query.filter(Ticket.status == status)
    if term:
        reference = term.removeprefix("#").strip()
        if reference.isascii() and reference.isdecimal() and len(reference) <= 10:
            number = int(reference)
            query = query.filter(Ticket.id == number if number <= 2147483647 else false())
        else:
            query = query.filter(Ticket.subject.icontains(term, autoescape=True))
    page_size = 20
    entries = query.order_by(activity_at.desc().nulls_last(), Ticket.id.desc()).offset(
        (page_no - 1) * page_size
    ).limit(page_size + 1).all()
    return render_template(
        "customer_portal.html", customer=customer, tickets=entries[:page_size],
        status_filter=status, search=term, counts=counts, page_no=page_no,
        has_more=len(entries) > page_size and page_no < 10000, csrf=csrf_token()
    )


@bp.route("/tickets/<int:ticket_id>", methods=["GET", "POST"])
def view_ticket(ticket_id):
    customer = get_customer()
    if customer is None:
        return redirect(url_for("customer_portal.login"))
    entry = db.session.query(Ticket.id, Ticket.subject, Ticket.status,
                             Ticket.created_at, CustomerReport.body).outerjoin(
        CustomerReport, CustomerReport.ticket_id == Ticket.id
    ).filter(Ticket.id == ticket_id, Ticket.customer_id == customer.id).one_or_none()
    if entry is None:
        return render_template("customer_portal.html", customer=customer, page="missing"), 404

    def render(status=200, **extra):
        return render_template("customer_portal.html", customer=customer, page="detail",
                               ticket=entry, messages=ticket_messages(ticket_id),
                               csrf=csrf_token(), **extra), status

    if request.method == "GET":
        return render()
    if request.content_length is not None and request.content_length > 65536:
        abort(413)
    check_csrf()
    body = request.form.get("message", "").strip()
    if not 1 <= len(body) <= 5000:
        return render(400, error="Write a message of up to 5,000 characters.", draft=body[:5000])
    recent = TicketMessage.query.join(Ticket).filter(
        Ticket.customer_id == customer.id, TicketMessage.sender == "customer",
        TicketMessage.created_at >= utcnow() - timedelta(minutes=5)
    ).count()
    if recent >= 10:
        return render(429, error="Too many messages. Please wait a few minutes.", draft=body)
    db.session.add(TicketMessage(ticket_id=ticket_id, sender="customer", body=body))
    db.session.commit()
    flash("Message sent to support.")
    return redirect(url_for("customer_portal.view_ticket", ticket_id=ticket_id, _anchor="messages"), code=303)


@bp.route("/staff/tickets/<int:ticket_id>/messages", methods=["GET", "POST"])
@login_required("agent", "admin")
def staff_messages(ticket_id):
    if not db.session.query(Ticket.id).filter_by(id=ticket_id).first():
        return bad("ticket not found", 404)
    if request.method == "GET":
        return jsonify([msg.public_fields() for msg in ticket_messages(ticket_id)])
    if not request.is_json:
        return bad("send JSON", 415)
    if request.content_length is not None and request.content_length > 65536:
        abort(413)
    body = json_body().get("body")
    if not isinstance(body, str) or not 1 <= len(body.strip()) <= 5000:
        return bad("write a message of up to 5,000 characters")
    message = TicketMessage(ticket_id=ticket_id, sender="support", body=body.strip())
    db.session.add(message)
    audit("ticket.public_reply", "ticket", ticket_id)
    db.session.commit()
    return jsonify(message.public_fields()), 201


@bp.route("/tickets/new", methods=["GET", "POST"])
def new_ticket():
    customer = get_customer()
    if customer is None:
        return redirect(url_for("customer_portal.login"))
    values = dict(customer=customer, page="new", csrf=csrf_token())
    if request.method == "GET":
        return render_template("customer_portal.html", **values)
    if request.content_length is not None and request.content_length > 65536:
        abort(413)
    check_csrf()
    subject = request.form.get("subject", "").strip()
    body = request.form.get("description", "").strip()
    values.update(subject=subject[:200], description=body[:5000])
    if not 1 <= len(subject) <= 200 or not 1 <= len(body) <= 5000:
        return render_template("customer_portal.html", **values,
                               error="Enter a subject (up to 200 characters) and a description (up to 5,000)."), 400
    recent = AuditEvent.query.filter_by(action="customer.ticket_created", entity="customer",
                                        entity_id=customer.id).filter(
        AuditEvent.created_at >= utcnow() - timedelta(minutes=10)
    ).count()
    if recent >= 5:
        return render_template("customer_portal.html", **values,
                               error="You have submitted several reports recently. Please try again in a few minutes."), 429

    ticket = Ticket(customer_id=customer.id, subject=subject, description=body,
                    status="open", priority="medium")
    db.session.add(ticket)
    db.session.flush()
    ticket_id = ticket.id
    db.session.add_all([
        CustomerReport(ticket_id=ticket_id, body=body),
        AuditEvent(action="customer.ticket_created", entity="customer", entity_id=customer.id,
                   detail=f"ticket_id={ticket_id}"),
    ])
    db.session.commit()
    flash(f"Report submitted. Your ticket reference is #{ticket_id}.")
    return redirect(url_for("customer_portal.view_ticket", ticket_id=ticket_id), code=303)


@bp.post("/logout")
def logout():
    check_csrf()
    session.pop("customer_login_id", None)
    session.pop("customer_csrf", None)
    return redirect(url_for("customer_portal.login"), code=303)


@bp.post("/accounts")
@login_required("admin")
def add_account():
    if not request.is_json:
        return bad("send JSON", 415)
    data = json_body()
    customer_id, username, password = (data.get(field) for field in ("customer_id", "username", "password"))
    if type(customer_id) is not int or customer_id < 1 or not db.session.get(Customer, customer_id):
        return bad("select an existing customer")
    if not isinstance(username, str) or not USERNAME.fullmatch(username.strip()):
        return bad("use 3 to 64 letters, numbers, dots, hyphens or underscores")
    if not isinstance(password, str) or not 12 <= len(password) <= 128:
        return bad("password must be 12 to 128 characters")
    account = CustomerLogin(customer_id=customer_id, username=username.strip().lower(),
                            password_hash=generate_password_hash(password))
    db.session.add(account)
    try:
        db.session.flush()
        audit("customer.login_created", "customer_login", account.id)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return bad("that customer or username already has a login", 409)
    return jsonify(id=account.id, customer_id=customer_id, username=account.username), 201
