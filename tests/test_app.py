import unittest
from unittest.mock import patch

from authlib.integrations.flask_client import OAuthError

from app import create_app


class TestApplication(unittest.TestCase):

    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_unauthenticated_user(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.location, "/login")

    def test_authenticated_user(self):
        with self.client.session_transaction() as session:
            session["user"] = {
                "sub": "123",
                "name": "Usuario"
            }

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_data(as_text=True),
            "Hola Mundo, Usuario"
        )

    @patch("app.auth.oauth")
    def test_successful_callback(self, mock_oauth):
        mock_oauth.keycloak.authorize_access_token.return_value = {
            "userinfo": {
                "sub": "123",
                "name": "Usuario"
            }
        }

        response = self.client.get("/callback")

        self.assertEqual(response.status_code, 302)

        with self.client.session_transaction() as session:
            self.assertEqual(session["user"]["name"], "Usuario")

    @patch("app.auth.oauth")
    def test_authentication_error(self, mock_oauth):
        mock_oauth.keycloak.authorize_access_token.side_effect = (
            OAuthError("access_denied")
        )

        response = self.client.get("/callback")

        self.assertEqual(response.status_code, 400)

    @patch("app.auth.oauth")
    def test_missing_user(self, mock_oauth):
        mock_oauth.keycloak.authorize_access_token.return_value = {}

        response = self.client.get("/callback")

        self.assertEqual(response.status_code, 401)


if __name__ == "__main__":
    unittest.main()