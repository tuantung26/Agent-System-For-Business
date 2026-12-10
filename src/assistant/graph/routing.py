def after_supervisor(state):
    return state["current_agent"]


def after_agent(state):
    return "approval" if state["pending"] else "supervisor"
