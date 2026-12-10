from src.assistant.repositories import conversation as repository
from src.assistant.security.tenant_scope import owns_conversation


def owned_thread(user, thread_id):
    thread = repository.find(thread_id)
    if thread is None or not owns_conversation(user, thread):
        return None
    return thread


def graph_config(thread_id):
    return {"configurable": {"thread_id": thread_id}, "recursion_limit": 35}
