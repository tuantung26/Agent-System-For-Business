from langgraph.types import interrupt

from src.assistant.mcp_client.executor import execute
from src.assistant.repositories.audit import record_tool
from src.assistant.security.rbac import USERS


def approval_node(agents):
    async def run(state):
        pending = state["pending"]
        approved = interrupt(pending)
        user = USERS[state["user_id"]]
        request = pending["call"]
        agent = agents[pending["agent"]]
        if approved is True:
            try:
                result = await execute(agent, user, request, approval_id=pending["id"])
                answer = agent.reply([result])
            except (PermissionError, RuntimeError) as error:
                answer = str(error)
        else:
            record_tool(user, request["name"], "rejected")
            answer = "Bạn đã từ chối thao tác."

        return {"pending": None, "agent_results": [*state["agent_results"], answer]}

    return run
