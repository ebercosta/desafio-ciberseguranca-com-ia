import os
import re
import unittest
from unittest.mock import patch

from werkzeug.security import generate_password_hash

with patch.dict(
    os.environ,
    {
        "FLASK_SECRET_KEY": "unit-test-secret-key-with-at-least-32-chars",
        "DEMO_USER": "admin",
        "DEMO_PASSWORD_HASH": generate_password_hash("test-password"),
    },
):
    from app_secure import create_app


class SecureFlaskAppTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app(
            {
                "SECRET_KEY": "unit-test-secret-key-with-at-least-32-chars",
                "DEMO_USER": "admin",
                "DEMO_PASSWORD_HASH": generate_password_hash("test-password"),
                "TESTING": True,
            }
        )
        self.client = self.app.test_client()

    def test_login_uses_csrf_and_hardened_session_cookie(self):
        login_page = self.client.get("/login")
        self.assertEqual(login_page.status_code, 200)
        token_match = re.search(
            rb'name="csrf_token" value="([^"]+)"', login_page.data
        )
        self.assertIsNotNone(token_match)

        response = self.client.post(
            "/login",
            data={
                "username": "admin",
                "password": "test-password",
                "csrf_token": token_match.group(1).decode(),
            },
        )

        self.assertEqual(response.status_code, 302)
        cookie = response.headers["Set-Cookie"].lower()
        self.assertIn("secure", cookie)
        self.assertIn("httponly", cookie)
        self.assertIn("samesite=lax", cookie)


    def test_admin_requires_the_configured_username(self):
        with self.client.session_transaction() as flask_session:
            flask_session["username"] = "unexpected-user"

        response = self.client.get("/admin")

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.headers["Location"])

    def test_username_is_html_escaped(self):
        with self.client.session_transaction() as flask_session:
            flask_session["username"] = "<script>alert(1)</script>"

        response = self.client.get("/")

        self.assertIn(b"&lt;script&gt;alert(1)&lt;/script&gt;", response.data)
        self.assertNotIn(b"<script>alert(1)</script>", response.data)

    def test_logout_rejects_get_and_requires_csrf_for_post(self):
        self.assertEqual(self.client.get("/logout").status_code, 405)
        self.assertEqual(self.client.post("/logout").status_code, 400)

    def test_logout_post_clears_the_authenticated_session(self):
        with self.client.session_transaction() as flask_session:
            flask_session["username"] = "admin"
            flask_session["_csrf_token"] = "test-csrf-token"

        response = self.client.post(
            "/logout", data={"csrf_token": "test-csrf-token"}
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.get("/admin").status_code, 302)

    def test_health_does_not_disclose_environment(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "ok"})

    def test_app_rejects_a_short_session_secret(self):
        with self.assertRaises(RuntimeError):
            create_app(
                {
                    "SECRET_KEY": "short",
                    "DEMO_USER": "admin",
                    "DEMO_PASSWORD_HASH": generate_password_hash("test-password"),
                }
            )


if __name__ == "__main__":
    unittest.main()
