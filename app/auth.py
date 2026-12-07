"""Login, roles, API tokens, user management and the audit log."""
import functools
import logging
import re
from datetime import timedelta

import click
from flask import (Blueprint, abort, current_app, g, jsonify, redirect,
                   render_template, request, session, url_for)
from itsdangerous import BadSignature, URLSafeTimedSerializer

from . import db
from .models import ROLES, AuditEvent, User, utcnow

bp = Blueprint("auth", __name__, cli_group=None)
log = logging.getLogger(__name__)
USERNAME = re.compile(r"^[A-Za-z0-9_.-]{3,64}$")
MIN_PASSWORD = 8
TOKEN_MAX_AGE = 8 * 60 * 60  # API tokens last one working day
# Compared against when the username is unknown, so both paths cost the same
_DUMMY_HASH = None


def bad(message, code=400):
    return jsonify(error=message), code


def json_body():
    """Return the JSON body as a dict; a list, string or number gets a 400."""
    data = request.get_json(silent=True)
    if data is None:
        return {}
    if not isinstance(data, dict):
        abort(400, description="request body must be a JSON object")
    return data


def _serializer():
    return URLSafeTimedSerializer(
        current_app.secret_key, salt="fiveops-api-token")


def issue_token(user):
    return _serializer().dumps({"uid": user.id})


def _user_from_token(header):
    if not header.startswith("Bearer "):
        return None
    try:
        data = _serializer().loads(header[7:].strip(), max_age=TOKEN_MAX_AGE)
    except BadSignature:  # also covers expired tokens
        return None
    return db.session.get(User, data.get("uid"))


@bp.before_app_request
def _forget_cached_user():
    # g can outlive one request when an app context is already active
    g.pop("user", None)


def current_user():
    """The signed-in user from the session cookie or a Bearer token."""
    if "user" not in g:
        user = None
        header = request.headers.get("Authorization", "")
        if header:
            user = _user_from_token(header)
        elif session.get("uid") is not None:
            user = db.session.get(User, session["uid"])
        g.user = user if user is not None and user.active else None
    return g.user


def login_required(*roles):
    """Reject anonymous callers (401) and callers without a role (403)."""
    def decorator(view):
        @functools.wraps(view)
        def wrapped(*args, **kwargs):
            user = current_user()
            if user is None:
                return bad("authentication required", 401)
            if roles and user.role not in roles:
                return bad("forbidden: needs role " + " or ".join(roles), 403)
            return view(*args, **kwargs)
        return wrapped
    return decorator


def audit(action, entity=None, entity_id=None, detail=None, user=None):
    """Add an audit row to the current transaction (caller commits)."""
    actor = user if user is not None else current_user()
    db.session.add(AuditEvent(
        user_id=actor.id if actor is not None else None,
        action=action, entity=entity, entity_id=entity_id,
        detail=(detail or None) and str(detail)[:255]))


def validate_new_user(username, password, role):
    if not USERNAME.match(username):
        return "username must be 3-64 letters, digits, dot, dash or underscore"
    if len(password) < MIN_PASSWORD:
        return f"password must be at least {MIN_PASSWORD} characters"
    if role not in ROLES:
        return "role must be " + " or ".join(ROLES)
    return None


def create_user(username, password, role="agent"):
    user = User(username=username, role=role)
    user.set_password(password)
    db.session.add(user)
    return user


def seed_admin(app):
    """Create the first admin from environment variables, once."""
    username = app.config.get("FIVEOPS_ADMIN_USERNAME")
    password = app.config.get("FIVEOPS_ADMIN_PASSWORD")
    if not username or not password:
        return
    if User.query.filter_by(username=username).first():
        return
    error = validate_new_user(username, password, "admin")
    if error:
        app.logger.error("admin seed skipped: %s", error)
        return
    user = create_user(username, password, "admin")
    db.session.flush()
    audit("user.seeded", "user", user.id, "role=admin", user=user)
    db.session.commit()
    app.logger.info("seeded admin user id=%s", user.id)


# ---- Pages -------------------------------------------------------------

@bp.get("/login")
@bp.get("/staff/login")
def login_page():
    if current_user() is not None:
        return redirect(url_for("dashboard"))
    return render_template("login.html")


# ---- Session and token API --------------------------------------------

@bp.post("/auth/login")
def login():
    global _DUMMY_HASH
    data = json_body()
    username = str(data.get("username", "")).strip()
    password = str(data.get("password", ""))
    user = User.query.filter_by(username=username).first() if username else None
    if user is None:
        if _DUMMY_HASH is None:
            _DUMMY_HASH = User()
            _DUMMY_HASH.set_password("not-a-real-password")
        _DUMMY_HASH.check_password(password)
    if user is None or not user.active or not user.check_password(password):
        audit("auth.login_failed", "user", user.id if user else None,
              user=user)
        db.session.commit()
        log.warning("login failed")  # never log usernames or passwords
        return bad("invalid username or password", 401)
    session.clear()
    session["uid"] = user.id
    session.permanent = True
    g.user = user
    audit("auth.login", "user", user.id)
    db.session.commit()
    return jsonify(user=user.to_dict(), token=issue_token(user))


@bp.post("/auth/logout")
def logout():
    user = current_user()
    if user is not None:
        audit("auth.logout", "user", user.id)
        db.session.commit()
    session.clear()
    return jsonify(status="logged out")


@bp.get("/auth/me")
@login_required()
def me():
    return jsonify(current_user().to_dict())


# ---- Users (admin manages individual accounts: no shared logins) -------

@bp.get("/users")
@login_required()
def list_users():
    return jsonify([u.to_dict() for u in User.query.order_by(User.id)])


@bp.post("/users")
@login_required("admin")
def add_user():
    data = json_body()
    username = str(data.get("username", "")).strip()
    password = str(data.get("password", ""))
    role = str(data.get("role", "agent"))
    error = validate_new_user(username, password, role)
    if error:
        return bad(error)
    if User.query.filter_by(username=username).first():
        return bad("username already exists", 409)
    user = create_user(username, password, role)
    db.session.flush()
    audit("user.created", "user", user.id, f"role={role}")
    db.session.commit()
    return jsonify(user.to_dict()), 201


@bp.patch("/users/<int:user_id>")
@login_required("admin")
def update_user(user_id):
    user = db.session.get(User, user_id)
    if user is None:
        return bad("user not found", 404)
    data = json_body()
    changes = []
    if "role" in data:
        if data["role"] not in ROLES:
            return bad("role must be " + " or ".join(ROLES))
        if user.id == current_user().id and data["role"] != user.role:
            return bad("you cannot change your own role")
        user.role = data["role"]
        changes.append(f"role={user.role}")
    if "active" in data:
        if not isinstance(data["active"], bool):
            return bad("active must be true or false")
        if user.id == current_user().id and not data["active"]:
            return bad("you cannot deactivate your own account")
        user.active = data["active"]
        changes.append(f"active={user.active}")
    if "password" in data:
        if len(str(data["password"])) < MIN_PASSWORD:
            return bad(f"password must be at least {MIN_PASSWORD} characters")
        user.set_password(str(data["password"]))
        changes.append("password reset")
    if not changes:
        return bad("nothing to update: send role, active or password")
    audit("user.updated", "user", user.id, ", ".join(changes))
    db.session.commit()
    return jsonify(user.to_dict())


# ---- Audit log ----------------------------------------------------------

@bp.get("/security/alerts")
@login_required("admin")
def security_alerts():
    """Advisory summary of audit events for this support desk."""
    now = utcnow()
    failed = AuditEvent.query.filter(
        AuditEvent.action.in_(("auth.login_failed", "customer.login_failed")),
        AuditEvent.created_at >= now - timedelta(minutes=30),
        AuditEvent.created_at <= now,
    ).count()
    changes = AuditEvent.query.filter(
        AuditEvent.action.in_(("user.created", "user.updated", "customer.login_created")),
        AuditEvent.created_at >= now - timedelta(hours=24),
        AuditEvent.created_at <= now,
    ).order_by(AuditEvent.created_at.desc(), AuditEvent.id.desc()).limit(10).all()
    response = jsonify(
        failed_signins=failed,
        repeated_failures=failed >= 3,
        account_changes=[event.to_dict() for event in changes],
    )
    response.headers["Cache-Control"] = "no-store"
    return response


@bp.get("/audit")
@login_required("admin")
def list_audit():
    try:
        limit = min(max(int(request.args.get("limit", 100)), 1), 500)
    except ValueError:
        return bad("limit must be a number")
    events = AuditEvent.query.order_by(AuditEvent.id.desc()).limit(limit)
    return jsonify([e.to_dict() for e in events])


# ---- CLI: flask --app "app:create_app()" create-user NAME --role admin --

@bp.cli.command("create-user")
@click.argument("username")
@click.option("--role", default="agent", type=click.Choice(ROLES))
@click.password_option()
def create_user_command(username, role, password):
    """Create a login account (the password is prompted, never echoed)."""
    error = validate_new_user(username, password, role)
    if error:
        raise click.ClickException(error)
    if User.query.filter_by(username=username).first():
        raise click.ClickException("username already exists")
    user = create_user(username, password, role)
    db.session.flush()
    audit("user.created", "user", user.id, f"role={role} (cli)", user=user)
    db.session.commit()
    click.echo(f"created {role} '{username}' (id {user.id})")
