import time


class UserAuthenticator:
    """
    Handles user login and account lockout.

    The user is locked out for five minutes after
    three consecutive failed login attempts.
    """

    # Login credentials required by the assignment
    VALID_USERNAME = "user123"
    VALID_PASSWORD = "Givemetheykey123"

    MAX_ATTEMPTS = 3
    LOCKOUT_DURATION = 300  # 5 minutes in seconds

    def __init__(self):
        """Initialise the authentication system."""
        self.failed_attempts = 0
        self.lockout_until = None

    def login(self, username, password):
        """
        Validate the supplied username and password.

        Returns:
            A tuple containing the login status and a message.
        """

        current_time = time.monotonic()

        # Check whether the account is currently locked
        if self.lockout_until is not None:

            if current_time < self.lockout_until:
                remaining_time = int(self.lockout_until - current_time) + 1

                return False, (
                    f"Account locked. Try again in "
                    f"{remaining_time} seconds."
                )

            # Lockout period has expired
            self.lockout_until = None
            self.failed_attempts = 0

        # Validate login credentials
        if (
            username == self.VALID_USERNAME
            and password == self.VALID_PASSWORD
        ):
            self.failed_attempts = 0
            return True, "Login successful. Welcome!"

        # Record an unsuccessful login attempt
        self.failed_attempts += 1

        attempts_left = self.MAX_ATTEMPTS - self.failed_attempts

        if self.failed_attempts >= self.MAX_ATTEMPTS:
            self.lockout_until = time.monotonic() + self.LOCKOUT_DURATION

            return False, (
                "Maximum login attempts reached. "
                "Your account is locked for 5 minutes."
            )

        return False, (
            f"Incorrect username or password. "
            f"{attempts_left} attempt(s) remaining."
        )