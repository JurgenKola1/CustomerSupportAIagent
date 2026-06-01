from flask import Flask

from backend.routes import admin, api, chat, pages


def register_routes(app: Flask) -> None:
    app.register_blueprint(pages.bp)
    app.register_blueprint(chat.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(api.bp)
