import unittest
from unittest.mock import patch

from src.assistant.security.approval import is_valid_approval, request_approval
from src.assistant.services.user import demo_login, session_user


class SecurityLifecycleTest(unittest.TestCase):
    def test_session_expires_and_is_removed(self):
        sessions = {}
        with patch("src.assistant.services.user.SESSION_TTL_SECONDS", 1):
            token, user = demo_login(sessions, "mai", "demo123")
        self.assertIs(session_user(sessions, token), user)
        sessions[token] = type(sessions[token])(user, 0)
        self.assertIsNone(session_user(sessions, token))
        self.assertNotIn(token, sessions)

    def test_approval_is_bound_to_exact_payload(self):
        call = {"name": "send_email", "arguments": {"body": "approved"}}
        pending = request_approval("email", call, "Send demo email")
        self.assertTrue(is_valid_approval(pending, "email", call))
        changed = {"name": "send_email", "arguments": {"body": "changed"}}
        self.assertFalse(is_valid_approval(pending, "email", changed))
        self.assertFalse(is_valid_approval(pending, "it", call))

    def test_expired_approval_is_rejected(self):
        call = {"name": "create_ticket", "arguments": {"description": "VPN"}}
        pending = request_approval("it", call, "Create ticket")
        pending["expires_at"] = 0
        self.assertFalse(is_valid_approval(pending, "it", call))


if __name__ == "__main__":
    unittest.main()
