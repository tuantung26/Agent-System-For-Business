from dataclasses import dataclass

from src.assistant.config.yaml_files import read_config


@dataclass(frozen=True)
class User:
    id: str
    tenant: str
    role: str
    name: str
    department: str


USERS = {
    "mai": User("mai", "acme", "admin", "Mai", "HR"),
    "an": User("an", "acme", "staff", "An", "IT"),
    "linh": User("linh", "orbit", "staff", "Linh", "OPS"),
}

ROLE_PERMISSIONS = read_config("permissions.yaml")


def has_permission(user: User, permission: str) -> bool:
    return permission in ROLE_PERMISSIONS[user.role]
