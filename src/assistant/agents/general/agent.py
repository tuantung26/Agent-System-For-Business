from src.assistant.agents.base import Agent, call
from src.assistant.rag.embeddings import normalize
from .prompt import PROMPT
from .tools import TOOLS


def plan(message):
    if "may gio" in normalize(message):
        return [call("current_time")]
    return []


def reply(results):
    return f"Bây giờ là {results[0]['time']}." if results else PROMPT


agent = Agent(TOOLS, plan, reply)
