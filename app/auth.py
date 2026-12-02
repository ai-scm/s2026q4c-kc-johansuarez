from authlib.integrations.flask_client import OAuth, OAuthError
from flask import (
    Blueprint,
    current_app,
    redirect,
    session,
    url_for,
)

oauth = OAuth()
auth = Blueprint("auth", __name__)


def init_auth(app):
    oauth.init_app(app)

    oauth.register(
        name="keycloak",
        client_id=app.config["KEYCLOAK_CLIENT_ID"],
        client_secret=app.config["KEYCLOAK_CLIENT_SECRET"],
        server_metadata_url=app.config["KEYCLOAK_METADATA_URL"],
        client_kwargs={
            "scope": "openid profile email",
            "code_challenge_method": "S256",
        },
    )

    app.register_blueprint(auth)


@auth.get("/login")
def login():
    return oauth.keycloak.authorize_redirect(
        current_app.config["KEYCLOAK_REDIRECT_URI"]
    )


@auth.get("/callback")
def callback():
    try:
        token = oauth.keycloak.authorize_access_token()
    except OAuthError:
        return "Error durante la autenticación", 400

    user = token.get("userinfo")

    if not user or not user.get("sub"):
        return "No se pudo identificar al usuario", 401

    session.clear()

    session["user"] = {
        "sub": user["sub"],
        "name": (
            user.get("name")
            or user.get("preferred_username")
            or user.get("email")
            or user["sub"]
        ),
    }

    return redirect(url_for("index"))