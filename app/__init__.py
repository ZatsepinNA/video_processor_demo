import os
from flask import Flask

from .config import configure_app
from .routes import register_routes


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = os.environ.get("FLASK_SECRET_KEY", "demo-secret-key")

    configure_app(app)
    register_routes(app)

    return app





