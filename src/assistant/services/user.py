from hmac import compare_digest
from secrets import token_urlsafe

from src.assistant.repositories.user import find_user


def demo_login(sessions, username, password):
    user = find_user(username)
    if user is None or not compare_digest(password.encode(), b"demo123"):
        return None
    token = token_urlsafe(32)
    sessions[token] = user
    return token, user
