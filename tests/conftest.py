import json
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from fastapi.testclient import TestClient

from apps.api.main import create_app


@contextmanager
def isolated_db():
    with TemporaryDirectory(prefix="assistant-test-") as directory:
        path = Path(directory) / "test.sqlite3"
        with (
            patch("src.assistant.db.session.DB_PATH", path),
            patch("src.assistant.mcp_client.connections.DB_PATH", path),
            patch.dict("os.environ", {"ASSISTANT_POSTGRES_URL": "", "ASSISTANT_LLM_URL": ""}),
        ):
            yield


@contextmanager
def api_client():
    with isolated_db(), TestClient(create_app()) as client:
        yield client


def login(client, name="mai"):
    result = client.post("/api/v1/users/login", json={"username": name, "password": "demo123"})
    result.raise_for_status()
    return {"Authorization": "Bearer " + result.json()["token"]}


def new_thread(client, headers):
    result = client.post("/api/v1/conversations", headers=headers)
    result.raise_for_status()
    return result.json()["id"]


def stream_events(response):
    response.raise_for_status()
    assert "text/event-stream" in response.headers["content-type"]
    events = []
    for block in response.text.strip().split("\n\n"):
        event, data = block.splitlines()
        events.append((event.removeprefix("event: "), json.loads(data.removeprefix("data: "))))
    return events


def ask(client, headers, thread, message):
    return stream_events(client.post(
        "/api/v1/chat", headers=headers, json={"thread_id": thread, "message": message},
    ))


def decide(client, headers, thread, approval, approved):
    return stream_events(client.post("/api/v1/approvals", headers=headers, json={
        "thread_id": thread, "approval_id": approval["id"], "approved": approved,
    }))
