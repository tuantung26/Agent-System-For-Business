import json

from src.assistant.db.session import connect
from mcp_servers.shared.actions import save_action


def events_for(user):
    with connect() as connection:
        rows = connection.execute(
            """SELECT payload FROM demo_actions
               WHERE tenant = ? AND actor = ? AND tool = 'create_event'
               ORDER BY rowid DESC LIMIT 10""",
            (user.tenant, user.id),
        )
        return [json.loads(row["payload"])["title"] for row in rows]


def record_event(user, action_id, title):
    return save_action(user, action_id, "create_event", {"title": title})
