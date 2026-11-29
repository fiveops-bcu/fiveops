import logging
import re

from flask import Blueprint, jsonify, request
from sqlalchemy import or_

from . import db
from .auth import audit, bad, current_user, login_required
from .models import PRIORITIES, STATUSES, Comment, Customer, Ticket, User

bp = Blueprint("tickets", __name__)
log = logging.getLogger(__name__)
EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
MAX_TEXT = 5000


def _assignee(value):
    """Return (user_id or None, error message or None)."""
    if value is None:
        return None, None
    if not isinstance(value, int) or isinstance(value, bool):
        return None, "assignee_id must be a user id or null"
    user = db.session.get(User, value)
    if user is None or not user.active:
        return None, "assignee not found"
    return user.id, None


@bp.post("/customers")
@login_required()
def create_customer():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip().lower()
    if not name or not EMAIL.match(email):
        return bad("name and a valid email are required")
    if Customer.query.filter_by(email=email).first():
        return bad("email already registered", 409)
    customer = Customer(name=name, email=email)
    db.session.add(customer)
    db.session.flush()
    audit("customer.created", "customer", customer.id)
    db.session.commit()
    log.info("customer created id=%s", customer.id)  # never log emails
    return jsonify(id=customer.id, name=name, email=email), 201


@bp.get("/customers")
@login_required()
def list_customers():
    return jsonify([
        c.to_dict() for c in Customer.query.order_by(Customer.id)
    ])


@bp.post("/tickets")
@login_required()
def create_ticket():
    data = request.get_json(silent=True) or {}
    subject = str(data.get("subject", "")).strip()
    customer_id = data.get("customer_id")
    if not subject or not isinstance(customer_id, int) \
            or isinstance(customer_id, bool):
        return bad("customer_id and subject are required")
    priority = data.get("priority", "medium")
    if priority not in PRIORITIES:
        return bad("priority must be " + ", ".join(PRIORITIES))
    assignee_id, error = _assignee(data.get("assignee_id"))
    if error:
        return bad(error)
    if db.session.get(Customer, customer_id) is None:
        return bad("customer not found", 404)
    description = str(data.get("description") or "").strip()[:MAX_TEXT]
    ticket = Ticket(customer_id=customer_id, subject=subject[:200],
                    description=description or None, priority=priority,
                    assignee_id=assignee_id)
    db.session.add(ticket)
    db.session.flush()
    audit("ticket.created", "ticket", ticket.id, f"priority={priority}")
    db.session.commit()
    log.info("ticket created id=%s", ticket.id)
    return jsonify(ticket.to_dict()), 201


@bp.get("/tickets")
@login_required()
def list_tickets():
    query = Ticket.query
    args = request.args
    if args.get("status"):
        query = query.filter_by(status=args["status"])
    if args.get("priority"):
        query = query.filter_by(priority=args["priority"])
    if args.get("customer_id"):
        if not args["customer_id"].isdigit():
            return bad("customer_id must be a number")
        query = query.filter_by(customer_id=int(args["customer_id"]))
    assignee = args.get("assignee")
    if assignee == "me":
        query = query.filter_by(assignee_id=current_user().id)
    elif assignee == "none":
        query = query.filter(Ticket.assignee_id.is_(None))
    elif assignee:
        if not assignee.isdigit():
            return bad("assignee must be me, none or a user id")
        query = query.filter_by(assignee_id=int(assignee))
    term = args.get("q", "").strip()
    if term:
        like = f"%{term}%"
        query = query.filter(or_(Ticket.subject.ilike(like),
                                 Ticket.description.ilike(like)))
    return jsonify([t.to_dict() for t in query.order_by(Ticket.id)])


def _get_ticket(ticket_id):
    return db.session.get(Ticket, ticket_id)


@bp.get("/tickets/<int:ticket_id>")
@login_required()
def get_ticket(ticket_id):
    ticket = _get_ticket(ticket_id)
    if ticket is None:
        return bad("ticket not found", 404)
    return jsonify(ticket.to_dict(with_comments=True))


@bp.patch("/tickets/<int:ticket_id>")
@login_required()
def update_ticket(ticket_id):
    ticket = _get_ticket(ticket_id)
    if ticket is None:
        return bad("ticket not found", 404)
    data = request.get_json(silent=True) or {}
    changes = []
    if "status" in data or not data:
        if data.get("status") not in STATUSES:
            return bad("status must be open, in_progress or closed")
        if data["status"] != ticket.status:
            changes.append(f"status {ticket.status}->{data['status']}")
        ticket.status = data["status"]
    if "priority" in data:
        if data["priority"] not in PRIORITIES:
            return bad("priority must be " + ", ".join(PRIORITIES))
        if data["priority"] != ticket.priority:
            changes.append(f"priority {ticket.priority}->{data['priority']}")
        ticket.priority = data["priority"]
    if "assignee_id" in data:
        assignee_id, error = _assignee(data["assignee_id"])
        if error:
            return bad(error)
        if assignee_id != ticket.assignee_id:
            changes.append(f"assignee {ticket.assignee_id}->{assignee_id}")
        ticket.assignee_id = assignee_id
    if "subject" in data or "description" in data:
        subject = str(data.get("subject", ticket.subject)).strip()
        if not subject:
            return bad("subject cannot be empty")
        ticket.subject = subject[:200]
        if "description" in data:
            text = str(data["description"] or "").strip()[:MAX_TEXT]
            ticket.description = text or None
        changes.append("details edited")
    if changes:
        audit("ticket.updated", "ticket", ticket.id, "; ".join(changes))
    db.session.commit()
    db.session.refresh(ticket)  # reload the assignee relationship
    return jsonify(ticket.to_dict())


@bp.delete("/tickets/<int:ticket_id>")
@login_required("admin")
def delete_ticket(ticket_id):
    ticket = _get_ticket(ticket_id)
    if ticket is None:
        return bad("ticket not found", 404)
    audit("ticket.deleted", "ticket", ticket.id, ticket.subject[:100])
    db.session.delete(ticket)
    db.session.commit()
    return "", 204


@bp.get("/tickets/<int:ticket_id>/comments")
@login_required()
def list_comments(ticket_id):
    ticket = _get_ticket(ticket_id)
    if ticket is None:
        return bad("ticket not found", 404)
    return jsonify([c.to_dict() for c in ticket.comments])


@bp.post("/tickets/<int:ticket_id>/comments")
@login_required()
def add_comment(ticket_id):
    ticket = _get_ticket(ticket_id)
    if ticket is None:
        return bad("ticket not found", 404)
    body = str((request.get_json(silent=True) or {}).get("body", "")).strip()
    if not body:
        return bad("body is required")
    comment = Comment(ticket_id=ticket.id, author_id=current_user().id,
                      body=body[:MAX_TEXT])
    db.session.add(comment)
    db.session.flush()
    audit("comment.added", "ticket", ticket.id)
    db.session.commit()
    return jsonify(comment.to_dict()), 201


@bp.get("/stats")
@login_required()
def stats():
    """Ticket counts by status and priority for the dashboard."""
    by_status = {s: 0 for s in STATUSES}
    by_priority = {p: 0 for p in PRIORITIES}
    rows = db.session.query(Ticket.status, Ticket.priority).all()
    for status, priority in rows:
        by_status[status] = by_status.get(status, 0) + 1
        by_priority[priority or "medium"] = \
            by_priority.get(priority or "medium", 0) + 1
    mine = Ticket.query.filter_by(assignee_id=current_user().id) \
        .filter(Ticket.status != "closed").count()
    return jsonify(total=len(rows), by_status=by_status,
                   by_priority=by_priority, open_assigned_to_me=mine)
