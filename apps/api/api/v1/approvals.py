from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse

from apps.api.dependencies import CurrentUser, require_thread
from apps.api.schemas.chat import Decision

from .chat import EVENT_STREAM, event_stream

router = APIRouter(tags=["approvals"])


@router.post("/approvals", response_class=StreamingResponse, responses=EVENT_STREAM)
async def decide(body: Decision, request: Request, user: CurrentUser):
    thread_id = str(body.thread_id)
    require_thread(user, thread_id)
    return event_stream(request.app.state.chat.run(user, thread_id, request.state.id, decision=body))
