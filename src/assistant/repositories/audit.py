from src.assistant.db.session import connect
from src.assistant.security.rbac import User


def record_tool(user: User, tool: str, status: str):
    with connect() as connection:
        connection.execute(
            "INSERT INTO audit (tenant, actor, tool, status) VALUES (?, ?, ?, ?)",
            (user.tenant, user.id, tool, status),
        )


def list_audit(user: User):
    with connect() as connection:
        rows = connection.execute(
            """SELECT actor, tool, status, created_at FROM audit
               WHERE tenant = ? ORDER BY id DESC LIMIT 30""",
            (user.tenant,),
        )
        return [dict(row) for row in rows]
