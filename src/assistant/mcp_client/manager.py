from contextlib import asynccontextmanager

from mcp import ClientSession

from .connections import connect_to_server


@asynccontextmanager
async def session_for(server):
    async with connect_to_server(server) as streams:
        async with ClientSession(streams[0], streams[1]) as session:
            await session.initialize()
            yield session
