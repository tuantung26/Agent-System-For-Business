import re

from src.assistant.agents.base import Agent, call
from src.assistant.rag.embeddings import normalize

from .tools import TOOLS


def plan(message):
    text = normalize(message.partition(":")[0])
    if "tao ticket" in text:
        return [call("create_ticket", description=message)]
    ticket = re.search(r"\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b", text)
    if "ticket" in text and ticket:
        return [call("get_ticket_status", ticket_id=ticket.group())]
    return [call("search_it_knowledge")]


def reply(results):
    result = results[0]
    if "answer" in result:
        return result["answer"]
    status = {"simulated": "Đã tạo ticket demo", "open": "Ticket đang mở", "unknown": "Không tìm thấy ticket"}
    return f"{status[result['status']]} · {result['id']}"


agent = Agent(TOOLS, plan, reply)
