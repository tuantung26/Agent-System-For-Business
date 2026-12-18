import asyncio
import json
import logging

from langchain_core.messages import HumanMessage
from langgraph.types import Command

from src.assistant.memory.conversation import pending_approval
from src.assistant.memory.store import save_summary
from src.assistant.memory.summarizer import summarize
from src.assistant.observability.metrics import count_event
from src.assistant.observability.tracing import record_stage
from src.assistant.repositories.conversation import name_if_new
from src.assistant.security.approval import is_valid_approval

from .conversation import graph_config

logger = logging.getLogger(__name__)


def sse(event, data):
    count_event(event)
    payload = json.dumps(data, ensure_ascii=False)
    return f"event: {event}\ndata: {payload}\n\n"


class ChatService:
    def __init__(self, graph):
        self.graph = graph
        self.locks = {}
        self.running = set()

    async def run(self, user, thread_id, request_id, **turn):
        queue = asyncio.Queue()
        task = asyncio.create_task(self.produce(queue, user, thread_id, request_id, **turn))
        self.running.add(task)
        task.add_done_callback(self.running.discard)
        while (event := await queue.get()) is not None:
            yield event

    async def produce(self, queue, user, thread_id, request_id, **turn):
        # Disconnecting from SSE leaves the current graph run and approval intact.
        try:
            async for event in self.advance(user, thread_id, request_id, **turn):
                queue.put_nowait(event)
        finally:
            queue.put_nowait(None)

    async def advance(self, user, thread_id, request_id, *, message=None, decision=None):
        # Mỗi thread có một lượt chạy để hai yêu cầu duyệt không resume cùng lúc.
        lock = self.locks.setdefault(thread_id, asyncio.Lock())
        async with lock:
            config = graph_config(thread_id)
            try:
                state = await self.graph.aget_state(config)
                pending = pending_approval(state)
                if decision is not None:
                    state_pending = state.values.get("pending")
                    if (
                        pending is None
                        or state_pending is None
                        or pending["id"] != decision.approval_id
                        or not is_valid_approval(
                            state_pending,
                            state_pending["agent"],
                            state_pending["call"],
                        )
                    ):
                        yield sse("error", {"message": "Yêu cầu phê duyệt đã hết hiệu lực."})
                        return
                    graph_input = Command(resume=decision.approved)
                else:
                    if state.next:
                        yield sse("error", {"message": "Hãy xử lý yêu cầu phê duyệt trước."})
                        return
                    name_if_new(thread_id, message)
                    graph_input = {
                        "messages": [HumanMessage(content=message)],
                        "user_id": user.id, "tenant_id": user.tenant, "thread_id": thread_id,
                        "task": message, "iteration_count": 0, "agent_results": [],
                        "queue": [], "current_agent": "supervisor", "pending": None, "final_answer": "",
                    }

                async for update in self.graph.astream(graph_input, config, stream_mode="updates"):
                    for node in update:
                        if not node.startswith("__"):
                            record_stage(request_id, node)
                            yield sse("stage", {"node": node})

                state = await self.graph.aget_state(config)
                pending = pending_approval(state)
                if pending:
                    yield sse("approval", pending)
                else:
                    save_summary(thread_id, summarize(state.values["messages"]))
                    yield sse("answer", {"text": state.values["final_answer"]})
            except Exception as error:
                logger.warning("request=%s graph failed (%s)", request_id, type(error).__name__)
                yield sse("error", {"message": "Luồng chat gặp lỗi. Hãy thử lại."})
