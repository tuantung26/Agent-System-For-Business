from src.assistant.agents.supervisor.agent import route_agents
from src.assistant.config.settings import MAX_AGENT_STEPS


async def supervisor(state):
    queue = await route_agents(state["task"]) if state["iteration_count"] == 0 else state["queue"]
    if not queue or state["iteration_count"] >= MAX_AGENT_STEPS:
        return {"current_agent": "final"}
    return {
        "current_agent": queue[0],
        "queue": queue[1:],
        "iteration_count": state["iteration_count"] + 1,
    }
