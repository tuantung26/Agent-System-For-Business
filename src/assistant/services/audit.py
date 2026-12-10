from src.assistant.repositories.audit import list_audit
from src.assistant.security.permissions import require_permission


def recent_activity(user):
    require_permission(user, "audit")
    return list_audit(user)
