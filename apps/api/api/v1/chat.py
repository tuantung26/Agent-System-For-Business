from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse

from apps.api.dependencies import CurrentUser, require_thread
from apps.api.schemas.agent import Stage
from apps.api.schemas.chat import ChatRequest

router = APIRouter(tags=["chat"])

EVENT_STREAM = {
    200: {
        "description": "SSE events: stage, answer, approval or error",
        "content": {"text/event-stream": {
            "schema": {"type": "string"},
            "example": 'event: stage\ndata: ' + Stage(node="hr").model_dump_json() + '\n\n',
        }},
    },
}


def event_stream(events):
    return StreamingResponse(events, media_type="text/event-stream", headers={
        "Cache-Control": "no-cache",
        "X-Accel-Buffering": "no",
    })


@router.post("/chat", response_class=StreamingResponse, responses=EVENT_STREAM)
async def chat(body: ChatRequest, request: Request, user: CurrentUser):
    thread_id = str(body.thread_id)
    require_thread(user, thread_id)
    return event_stream(request.app.state.chat.run(user, thread_id, request.state.id, message=body.message))
