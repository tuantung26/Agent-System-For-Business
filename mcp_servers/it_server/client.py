from src.assistant.db.session import connect
from mcp_servers.shared.actions import save_action


def create_demo_ticket(user, action_id, description):
    return save_action(user, action_id, "create_ticket", {"description": description})


def ticket_status(user, ticket_id):
    with connect() as connection:
        row = connection.execute(
            """SELECT id FROM demo_actions WHERE id = ? AND tenant = ?
               AND actor = ? AND tool = 'create_ticket'""",
            (ticket_id, user.tenant, user.id),
        ).fetchone()
    return {"status": "open" if row else "unknown", "id": ticket_id}
