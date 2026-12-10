from src.assistant.security.permissions import require_permission

from .registry import TOOLS


def select_tool(agent, user, name):
    if name not in agent.tools:
        raise PermissionError("Tool nằm ngoài danh sách được phép của agent.")
    tool = TOOLS[name]
    require_permission(user, tool.permission)
    return tool
