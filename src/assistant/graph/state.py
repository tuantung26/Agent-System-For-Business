from typing import Annotated, TypedDict

from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages

from src.assistant.agents.supervisor.schemas import AgentName


class AgentState(TypedDict, total=False):
    messages: Annotated[list[AnyMessage], add_messages]
    user_id: str
    tenant_id: str
    thread_id: str
    task: str
    queue: list[AgentName]
    current_agent: str
    agent_results: list[str]
    iteration_count: int
    pending: dict | None
    final_answer: str
