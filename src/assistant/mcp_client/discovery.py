from .manager import session_for


async def discover(server):
    async with session_for(server) as session:
        response = await session.list_tools()
        return {tool.name: tool.inputSchema for tool in response.tools}
