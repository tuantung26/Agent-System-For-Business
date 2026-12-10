from .rbac import User, has_permission


def require_permission(user: User, permission: str):
    if not has_permission(user, permission):
        raise PermissionError("Tài khoản thiếu quyền cho thao tác này.")
