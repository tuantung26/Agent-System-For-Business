import asyncio
import logging

from mcp_servers.shared.auth import action_scope, sign_actor
from src.assistant.repositories.audit import record_tool
from src.assistant.tools.filters import select_tool
from src.assistant.tools.policies import validate_approval

from .adapter import unpack_result
from .manager import session_for

logger = logging.getLogger(__name__)


async def execute(agent, user, call, approval_id=None):
    name = call["name"]
    try:
        tool = select_tool(agent, user, name)
        validate_approval(tool, approval_id)
        arguments = dict(call["arguments"])
        scope = "read"
        if tool.approval:
            arguments["action_id"] = approval_id
            scope = action_scope(name, approval_id, arguments)
        arguments["actor"] = sign_actor(user, scope)
        async with asyncio.timeout(20):
            async with session_for(tool.server) as session:
                result = unpack_result(await session.call_tool(name, arguments))
    except PermissionError:
        record_tool(user, name, "denied")
        raise
    except Exception as error:
        record_tool(user, name, "error")
        logger.warning("MCP tool %s failed (%s)", name, type(error).__name__)
        raise RuntimeError("Tool MCP hiện không phản hồi. Hãy thử lại.") from error

    record_tool(user, name, "ok")
    return result
