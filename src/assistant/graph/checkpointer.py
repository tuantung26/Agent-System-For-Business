import os
from contextlib import asynccontextmanager

from langgraph.checkpoint.memory import InMemorySaver


@asynccontextmanager
async def open_checkpointer():
    uri = os.environ.get("ASSISTANT_POSTGRES_URL")
    if uri:
        from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver

        async with AsyncPostgresSaver.from_conn_string(uri) as saver:
            await saver.setup()
            yield saver
    else:
        yield InMemorySaver()
