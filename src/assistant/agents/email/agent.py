from src.assistant.agents.base import Agent, call
from src.assistant.rag.embeddings import normalize

from .tools import TOOLS


def plan(message):
    text = normalize(message.partition(":")[0])
    content = message.partition(":")[2].strip() or message
    if "tao lich" in text or "tao su kien" in text:
        return [call("create_event", title=content)]
    if "lich" in text or "su kien" in text:
        return [call("list_events")]
    if "gui email" in text:
        return [call("send_email", body=content)]
    if "soan email" in text:
        return [call("draft_email", body=content)]
    return [call("search_emails")]


def reply(results):
    result = results[0]
    if "events" in result:
        return ", ".join(result["events"]) or "Lịch demo của bạn đang trống."
    if "title" in result:
        return f"Đã tạo sự kiện demo «{result['title']}»."
    if "subject" in result:
        return result["subject"]
    if "id" in result:
        return f"Đã ghi nhận gửi email demo đến {result['to']}."
    return f"Bản nháp gửi {result['to']}\n\n{result['body']}"


agent = Agent(TOOLS, plan, reply)
