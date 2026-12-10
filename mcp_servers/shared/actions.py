import json

from src.assistant.db.session import connect


def save_action(user, action_id, tool, payload):
    with connect() as connection:
        connection.execute(
            "INSERT OR IGNORE INTO demo_actions VALUES (?, ?, ?, ?, ?)",
            (action_id, user.tenant, user.id, tool, json.dumps(payload, ensure_ascii=False)),
        )
    return {"id": action_id, "status": "simulated", **payload}
