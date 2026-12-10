from src.assistant.agents.base import Agent, call
from src.assistant.rag.citations import cite

from .tools import TOOLS


def plan(message):
    return [call("search_documents", query=message)]


def reply(results):
    matches = results[0]["matches"]
    return "\n\n".join(f"{cite(chunk)} {chunk['text']}" for chunk in matches) or "Chưa tìm thấy đoạn tài liệu phù hợp."


agent = Agent(TOOLS, plan, reply)
