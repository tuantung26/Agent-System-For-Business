from uuid import uuid4


def request_approval(agent, call, description):
    return {"id": str(uuid4()), "agent": agent, "call": call, "description": description}
