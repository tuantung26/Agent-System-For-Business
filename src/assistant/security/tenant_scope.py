from .rbac import User


def owns_conversation(user: User, conversation) -> bool:
    return conversation["tenant"] == user.tenant and conversation["owner"] == user.id
