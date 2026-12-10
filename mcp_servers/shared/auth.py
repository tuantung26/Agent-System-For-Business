import json
from hmac import compare_digest, digest

from mcp_servers.shared.errors import AccessDenied
from src.assistant.security.rbac import USERS, has_permission
from src.assistant.security.secrets import MCP_SECRET


def signature(value: str) -> str:
    return digest(MCP_SECRET.encode(), value.encode(), "sha256").hex()


def sign_actor(user, scope="read") -> str:
    return f"{user.id}.{signature(f'{user.id}:{scope}')}"


def action_scope(tool, action_id, arguments):
    return json.dumps([tool, action_id, arguments], ensure_ascii=False, sort_keys=True)


def authorize(actor: str, permission: str, scope="read"):
    user_id, _, token = actor.partition(".")
    user = USERS.get(user_id)
    expected = signature(f"{user_id}:{scope}")
    if user is None or not compare_digest(token.encode(), expected.encode()):
        raise AccessDenied("Danh tính MCP không hợp lệ.")
    if not has_permission(user, permission):
        raise AccessDenied("Tài khoản thiếu quyền cho tool này.")
    return user
