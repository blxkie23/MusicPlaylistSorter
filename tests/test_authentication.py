import unittest
from authentication import UserAuthenticator


class TestAuthentication(unittest.TestCase):

    def setUp(self):
        self.auth = UserAuthenticator()

    def test_successful_login(self):
        success, message = self.auth.login(
            "user123",
            "Givemetheykey123"
        )

        self.assertTrue(success)
        self.assertEqual(message, "Login successful. Welcome!")

    def test_incorrect_password(self):
        success, message = self.auth.login(
            "user123",
            "wrongpassword"
        )

        self.assertFalse(success)
        self.assertIn("2 attempt(s) remaining", message)

    def test_account_locks_after_three_failures(self):
        for _ in range(3):
            success, message = self.auth.login(
                "wronguser",
                "wrongpassword"
            )

        self.assertFalse(success)
        self.assertIn("locked for 5 minutes", message)

    def test_login_blocked_during_lockout(self):
        for _ in range(3):
            self.auth.login("wronguser", "wrongpassword")

        success, message = self.auth.login(
            "user123",
            "Givemetheykey123"
        )

        self.assertFalse(success)
        self.assertIn("Account locked", message)


if __name__ == "__main__":
    unittest.main()