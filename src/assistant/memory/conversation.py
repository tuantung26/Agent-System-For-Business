def snapshot_messages(state):
    return [
        {"role": "user" if message.type == "human" else "assistant", "text": message.content}
        for message in state.values.get("messages", []) if message.type in {"human", "ai"}
    ]


def pending_approval(state):
    if not state.next:
        return None
    pending = state.values.get("pending")
    if pending is None:
        return None
    return {
        "id": pending["id"],
        "description": pending["description"],
        "arguments": pending["call"]["arguments"],
        "expires_at": pending.get("expires_at"),
    }
