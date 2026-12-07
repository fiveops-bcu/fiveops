import logging
import os
import secrets
from datetime import timedelta

from flask import Flask, jsonify, redirect, render_template, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect, text
from werkzeug.exceptions import HTTPException

db = SQLAlchemy()

# Columns added after the first release. db.create_all() never alters an
# existing table, so add them in place (works on SQLite and PostgreSQL).
NEW_TICKET_COLUMNS = {
    "description": "TEXT",
    "priority": "VARCHAR(10) NOT NULL DEFAULT 'medium'",
    "assignee_id": "INTEGER",
    "updated_at": "TIMESTAMP",
}


def upgrade_schema():
    columns = {c["name"] for c in inspect(db.engine).get_columns("ticket")}
    missing = [n for n in NEW_TICKET_COLUMNS if n not in columns]
    with db.engine.begin() as conn:
        for name in missing:
            # Names come from the constant above, never from user input
            conn.execute(text(  # nosec B608
                f"ALTER TABLE ticket ADD COLUMN {name} "
                f"{NEW_TICKET_COLUMNS[name]}"))
    return missing


def _secret_key(app):
    key = os.environ.get("SECRET_KEY")
    if not key:
        # A random key keeps a forgotten setting safe; sessions and API
        # tokens then reset whenever the app restarts.
        key = secrets.token_hex(32)
        if not app.testing:
            app.logger.warning("SECRET_KEY not set: using a random key")
    return key


def create_app(test_config=None):
    app = Flask(__name__)
    logging.basicConfig(level=logging.INFO)
    app.config.update(
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get(
            "SESSION_COOKIE_SECURE", "false").lower() == "true",
        PERMANENT_SESSION_LIFETIME=timedelta(hours=8),
        # First admin account; passwords come from the environment only
        FIVEOPS_ADMIN_USERNAME=os.environ.get("FIVEOPS_ADMIN_USERNAME"),
        FIVEOPS_ADMIN_PASSWORD=os.environ.get("FIVEOPS_ADMIN_PASSWORD"),
    )
    if test_config:
        app.config.update(test_config)
    else:
        # The password arrives from the environment, never from code
        app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]
    if not app.config.get("SECRET_KEY"):
        app.config["SECRET_KEY"] = _secret_key(app)

    db.init_app(app)
    from . import models  # noqa: F401  (registers the tables)
    from .auth import bp as auth_bp
    from .auth import current_user, seed_admin
    from .tickets import bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(bp)
    from .customer_portal import bp as customer_portal_bp
    app.register_blueprint(customer_portal_bp)
    from .jenkins_status import bp as jenkins_bp, controller_origin
    app.register_blueprint(jenkins_bp)
    with app.app_context():
        try:
            db.create_all()
            added = upgrade_schema()
            if added:
                app.logger.info("schema: added ticket columns %s", added)
            seed_admin(app)
        except Exception as exc:  # never log the message: it may hold a host
            app.logger.error("startup: database unreachable (%s)",
                             type(exc).__name__)
            db.session.remove()

    @app.get("/health")
    def health():
        # Healthy only if the database answers too
        try:
            db.session.execute(text("SELECT 1"))
        except Exception as exc:  # never log the message: it may hold a host
            app.logger.error("health: database unreachable (%s)",
                             type(exc).__name__)
            return jsonify(status="error", database="down"), 503
        return jsonify(status="ok")

    @app.get("/version")
    def version():
        return jsonify(version=os.environ.get("APP_VERSION", "dev"))

    @app.get("/staff", strict_slashes=False)
    def staff_entry():
        if current_user() is None:
            return redirect(url_for("auth.login_page"))
        return redirect(url_for("dashboard"))

    @app.get("/")
    def welcome():
        return render_template("welcome.html")

    @app.get("/staff/dashboard", strict_slashes=False)
    def dashboard():
        user = current_user()
        if user is None:
            return redirect(url_for("auth.login_page"))
        return render_template("dashboard.html", user=user,
                               jenkins_origin=controller_origin() if user.role == "admin" else None)

    @app.errorhandler(404)
    def not_found(_exc):
        return jsonify(error="not found"), 404

    @app.errorhandler(405)
    def method_not_allowed(_exc):
        return jsonify(error="method not allowed"), 405

    @app.errorhandler(HTTPException)
    def handle_http_exception(exc):
        return jsonify(error=exc.description or exc.name), exc.code

    if not app.testing:
        from prometheus_flask_exporter import PrometheusMetrics
        PrometheusMetrics(app)  # adds /metrics for Prometheus

    return app
