import pathlib
import unittest


class FrontendRequestResilienceTests(unittest.TestCase):
    def test_api_client_bounds_requests_and_cleans_up_timeout(self):
        source = (pathlib.Path(__file__).resolve().parents[1] / "web" / "app.js").read_text()
        self.assertIn("new AbortController()", source)
        self.assertIn("setTimeout(() => controller.abort(), 15000)", source)
        self.assertIn("error.name === 'AbortError'", source)
        self.assertIn("clearTimeout(timeout)", source)

    def test_api_client_handles_unreachable_and_unreadable_responses(self):
        source = (pathlib.Path(__file__).resolve().parents[1] / "web" / "app.js").read_text()
        self.assertIn("Unable to reach Market Memory", source)
        self.assertIn("server returned an unreadable response", source)
        self.assertIn("response.json()", source)

    def test_api_client_preserves_auth_expiry_behavior(self):
        source = (pathlib.Path(__file__).resolve().parents[1] / "web" / "app.js").read_text()
        self.assertIn("response.status === 401", source)
        self.assertIn("showAuth()", source)


if __name__ == "__main__":
    unittest.main()
