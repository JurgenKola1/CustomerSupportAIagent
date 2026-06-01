import os
from datetime import datetime

from dotenv import load_dotenv
from flask import Flask

from backend.config import FRONTEND_DIR, default_database_url
from backend.extensions import db, migrate
import backend.models  # noqa: F401 — register models for Flask-Migrate
from backend.routes import register_routes

load_dotenv()


def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder=str(FRONTEND_DIR / "templates"),
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL", default_database_url()
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate.init_app(app, db)
    register_routes(app)

    @app.template_filter("local_datetime")
    def local_datetime_filter(value: datetime | None) -> str:
        if value is None:
            return "—"
        if value.tzinfo is None:
            return value.strftime("%Y-%m-%d %H:%M")
        return value.astimezone().strftime("%Y-%m-%d %H:%M")

    return app
