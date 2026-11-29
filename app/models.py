from datetime import datetime, timezone

from werkzeug.security import check_password_hash, generate_password_hash

from . import db

ROLES = ("admin", "agent")
STATUSES = ("open", "in_progress", "closed")
PRIORITIES = ("low", "medium", "high", "urgent")


def utcnow():
    return datetime.now(timezone.utc)


def iso(value):
    """Return an ISO 8601 string; SQLite drops the time zone, so add UTC."""
    if value is None:
        return None
    if value.tzinfo is None:
        value = value.replace(tzinfo=timezone.utc)
    return value.isoformat()


class User(db.Model):
    # "user" is a reserved word in PostgreSQL, so use a clearer table name
    __tablename__ = "app_user"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(10), nullable=False, default="agent")
    active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime, default=utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "role": self.role,
            "active": self.active,
            "created_at": iso(self.created_at),
        }


class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(254), nullable=False, unique=True)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email}


class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(
        db.Integer, db.ForeignKey("customer.id"), nullable=False)
    subject = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(20), nullable=False, default="open")
    priority = db.Column(db.String(10), nullable=False, default="medium")
    assignee_id = db.Column(db.Integer, db.ForeignKey("app_user.id"))
    created_at = db.Column(db.DateTime, default=utcnow)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)

    assignee = db.relationship("User", lazy="joined")
    comments = db.relationship(
        "Comment", backref="ticket", cascade="all, delete-orphan",
        order_by="Comment.id")

    def to_dict(self, with_comments=False):
        data = {
            "id": self.id,
            "customer_id": self.customer_id,
            "subject": self.subject,
            "description": self.description,
            "status": self.status,
            "priority": self.priority or "medium",
            "assignee_id": self.assignee_id,
            "assignee": self.assignee.username if self.assignee else None,
            "created_at": iso(self.created_at),
            "updated_at": iso(self.updated_at),
        }
        if with_comments:
            data["comments"] = [c.to_dict() for c in self.comments]
        return data


class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(
        db.Integer, db.ForeignKey("ticket.id"), nullable=False)
    author_id = db.Column(
        db.Integer, db.ForeignKey("app_user.id"), nullable=False)
    body = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow)

    author = db.relationship("User", lazy="joined")

    def to_dict(self):
        return {
            "id": self.id,
            "ticket_id": self.ticket_id,
            "author": self.author.username if self.author else None,
            "body": self.body,
            "created_at": iso(self.created_at),
        }


class AuditEvent(db.Model):
    """Who did what and when, for release and access traceability."""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("app_user.id"))
    action = db.Column(db.String(40), nullable=False)
    entity = db.Column(db.String(20))
    entity_id = db.Column(db.Integer)
    detail = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=utcnow)

    user = db.relationship("User", lazy="joined")

    def to_dict(self):
        return {
            "id": self.id,
            "user": self.user.username if self.user else None,
            "action": self.action,
            "entity": self.entity,
            "entity_id": self.entity_id,
            "detail": self.detail,
            "created_at": iso(self.created_at),
        }
