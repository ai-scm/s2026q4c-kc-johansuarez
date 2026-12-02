import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.environ["FLASK_SECRET_KEY"]

    KEYCLOAK_URL = os.environ["KEYCLOAK_URL"]
    KEYCLOAK_REALM = os.environ["KEYCLOAK_REALM"]
    KEYCLOAK_CLIENT_ID = os.environ["KEYCLOAK_CLIENT_ID"]
    KEYCLOAK_CLIENT_SECRET = os.environ["KEYCLOAK_CLIENT_SECRET"]
    KEYCLOAK_REDIRECT_URI = os.environ["KEYCLOAK_REDIRECT_URI"]

    KEYCLOAK_METADATA_URL = (
        f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}"
        "/.well-known/openid-configuration"
    )

    SESSION_COOKIE_NAME = "dummy_app_session"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = False