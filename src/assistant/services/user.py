from dataclasses import dataclass
from hmac import compare_digest
from secrets import token_urlsafe
from time import time

from src.assistant.config.settings import SESSION_TTL_SECONDS
from src.assistant.repositories.user import find_user


@dataclass(frozen=True)
class Session:
    user: object
    expires_at: float


def demo_login(sessions, username, password):
    user = find_user(username)
    valid_password = compare_digest(password.encode(), b"demo123")
    if user is None or not valid_password:
        return None
    token = token_urlsafe(32)
    sessions[token] = Session(user, time() + SESSION_TTL_SECONDS)
    return token, user


def session_user(sessions, token):
    session = sessions.get(token)
    if session is None:
        return None
    if session.expires_at <= time():
        sessions.pop(token, None)
        return None
    return session.user
