import logging
import os

from flask import Flask, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from werkzeug.exceptions import HTTPException

db = SQLAlchemy()


def create_app(test_config=None):
    app = Flask(__name__)
    if test_config:
        app.config.update(test_config)
    else:
        # The password arrives from the environment, never from code
        app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]

    logging.basicConfig(level=logging.INFO)
    db.init_app(app)
    from . import models  # noqa: F401  (registers the tables)
    from .tickets import bp
    app.register_blueprint(bp)
    with app.app_context():
        try:
            db.create_all()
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

    @app.get("/")
    def dashboard():
        return render_template("dashboard.html")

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
