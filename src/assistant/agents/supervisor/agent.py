import logging

import httpx
from pydantic import ValidationError

from src.assistant.config.yaml_files import read_config
from src.assistant.llm.factory import routing_model
from src.assistant.llm.structured_output import RoutingResult
from src.assistant.rag.embeddings import normalize
from .prompt import PROMPT
from .schemas import AgentName

KEYWORDS = read_config("agents.yaml")
logger = logging.getLogger(__name__)


def choose_agents(message: str) -> list[AgentName]:
    # Phần sau dấu hai chấm thường chứa nội dung thao tác, ví dụ nội dung email.
    text = normalize(message.partition(":")[0])
    selected = [agent for agent, keywords in KEYWORDS.items() if any(word in text for word in keywords)]
    return selected or ["general"]


async def route_agents(message: str) -> list[AgentName]:
    selected = choose_agents(message)
    model = routing_model()
    if selected != ["general"] or model is None:
        return selected
    try:
        payload = await model.choose(PROMPT, message)
        return list(dict.fromkeys(RoutingResult.model_validate_json(payload).agents))
    except (httpx.HTTPError, KeyError, TypeError, IndexError, ValueError, ValidationError):
        logger.info("LLM routing unavailable; using local rules")
        return selected
