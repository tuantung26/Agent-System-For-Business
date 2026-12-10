from mcp_servers.shared.actions import save_action

DEMO_RECIPIENT = "demo@example.test"


def draft(body):
    return {"to": DEMO_RECIPIENT, "body": body}


def record_send(user, action_id, body):
    return save_action(user, action_id, "send_email", draft(body))
