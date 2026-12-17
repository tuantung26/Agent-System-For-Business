import hashlib
import json
from time import time
from uuid import uuid4

from src.assistant.config.settings import APPROVAL_TTL_SECONDS


def approval_fingerprint(agent, call):
    payload = json.dumps({"agent": agent, "call": call}, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(payload.encode()).hexdigest()


def request_approval(agent, call, description):
    return {
        "id": str(uuid4()),
        "agent": agent,
        "call": call,
        "description": description,
        "created_at": time(),
        "expires_at": time() + APPROVAL_TTL_SECONDS,
        "fingerprint": approval_fingerprint(agent, call),
    }


def is_valid_approval(pending, agent, call):
    if not pending or pending.get("expires_at", 0) <= time():
        return False
    return (
        pending.get("agent") == agent
        and pending.get("fingerprint") == approval_fingerprint(agent, call)
    )
