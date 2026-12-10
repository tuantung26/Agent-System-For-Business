from src.assistant.security.rbac import USERS


def validate_context(state):
    user = USERS.get(state["user_id"])
    if user is None or user.tenant != state["tenant_id"]:
        raise PermissionError("Ngữ cảnh người dùng không hợp lệ.")
    return {}
