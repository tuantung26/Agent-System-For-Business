from src.assistant.agents.base import Agent, call
from src.assistant.rag.embeddings import normalize

from .tools import TOOLS


def plan(message):
    text = normalize(message)
    if "ho so" in text or "thong tin nhan vien" in text:
        return [call("get_employee_profile")]
    requests = []
    policy = "chinh sach" in text or "quy dinh" in text
    if not policy or "con bao nhieu" in text or "so du" in text:
        requests.append(call("get_leave_balance"))
    if policy:
        requests.append(call("get_leave_policy"))
    return requests


def reply(results):
    lines = []
    for result in results:
        if "days" in result:
            lines.append(f"Bạn còn {result['days']} ngày phép.")
        elif "policy" in result:
            lines.append(result["policy"])
        else:
            lines.append(f"{result['name']} · {result['tenant']} · {result['role']}")
    return "\n".join(lines)


agent = Agent(TOOLS, plan, reply)
