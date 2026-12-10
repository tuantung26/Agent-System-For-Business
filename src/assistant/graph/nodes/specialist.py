from src.assistant.mcp_client.executor import execute
from src.assistant.repositories.audit import record_tool
from src.assistant.security.approval import request_approval
from src.assistant.security.rbac import USERS
from src.assistant.tools.filters import select_tool
from src.assistant.tools.local_tools import LOCAL_TOOLS


def specialist(name, agent):
    async def run(state):
        user = USERS[state["user_id"]]
        results = []
        try:
            for request in agent.plan(state["task"]):
                if request["name"] in LOCAL_TOOLS and request["name"] in agent.tools:
                    results.append(LOCAL_TOOLS[request["name"]]())
                    continue
                try:
                    tool = select_tool(agent, user, request["name"])
                except PermissionError:
                    record_tool(user, request["name"], "denied")
                    raise
                if tool.approval:
                    return {"pending": request_approval(name, request, tool.approval)}
                results.append(await execute(agent, user, request))
            answer = agent.reply(results)
        except (PermissionError, RuntimeError) as error:
            answer = str(error)
        return {"agent_results": [*state["agent_results"], answer]}

    return run
