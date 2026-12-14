"""Guard the dashboard's shared API client against ambiguous network failures."""
import unittest
from pathlib import Path

class FrontendRequestResilience(unittest.TestCase):
    def test_api_client_has_bounded_wait_and_clear_failure_states(self):
        source = (Path(__file__).resolve().parents[1] / "web" / "app.js").read_text()
        self.assertIn("new AbortController()", source)
        self.assertIn("setTimeout(() => controller.abort(), 15000)", source)
        self.assertIn("The request took longer than 15 seconds", source)
        self.assertIn("Cannot reach Market Memory", source)
        self.assertIn("unreadable response", source)
        self.assertIn("clearTimeout(timeout)", source)

    def test_authentication_failure_still_returns_user_to_sign_in(self):
        source = (Path(__file__).resolve().parents[1] / "web" / "app.js").read_text()
        self.assertIn("response.status === 401 && !['login','register'].includes(path)", source)
        self.assertIn("showAuth()", source)

if __name__ == "__main__":
    unittest.main()
