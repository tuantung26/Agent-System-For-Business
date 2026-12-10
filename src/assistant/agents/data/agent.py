from src.assistant.agents.base import Agent, call
from src.assistant.rag.embeddings import normalize

from .tools import TOOLS


def plan(message):
    if "schema" in normalize(message):
        return [call("get_schema")]
    return [call("get_report")]


def reply(results):
    result = results[0]
    if "reports" in result:
        return "Báo cáo khả dụng: " + ", ".join(result["reports"])
    return f"Tenant của bạn có {result['total']} hành động demo đã được ghi nhận."


agent = Agent(TOOLS, plan, reply)
