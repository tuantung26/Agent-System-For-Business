from uuid import UUID

from fastapi import APIRouter, Request

from apps.api.dependencies import CurrentUser, require_thread
from apps.api.schemas.chat import History
from src.assistant.memory.conversation import pending_approval, snapshot_messages
from src.assistant.memory.store import get_summary
from src.assistant.repositories.conversation import create, list_for
from src.assistant.services.conversation import graph_config

router = APIRouter(prefix="/conversations", tags=["conversations"])


@router.get("")
def conversations(user: CurrentUser):
    return list_for(user)


@router.post("", status_code=201)
def new_conversation(user: CurrentUser):
    return create(user)


@router.get("/{thread_id}", response_model=History)
async def history(thread_id: UUID, request: Request, user: CurrentUser):
    require_thread(user, str(thread_id))
    snapshot = await request.app.state.chat.graph.aget_state(graph_config(str(thread_id)))
    return {
        "messages": snapshot_messages(snapshot),
        "approval": pending_approval(snapshot),
        "summary": get_summary(str(thread_id)),
    }
