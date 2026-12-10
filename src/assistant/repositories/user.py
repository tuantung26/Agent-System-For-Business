from src.assistant.security.rbac import USERS


def find_user(user_id):
    return USERS.get(user_id)
