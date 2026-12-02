from flask import Flask, Response, redirect, session, url_for

from .auth import init_auth
from .config import Config


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    init_auth(app)

    @app.get("/")
    def index():
        user = session.get("user")

        if not user:
            return redirect(url_for("auth.login"))

        return Response(
            f"Hola Mundo, {user['name']}",
            mimetype="text/plain",
        )

    return app