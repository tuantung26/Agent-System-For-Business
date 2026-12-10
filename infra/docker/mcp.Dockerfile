FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.11.0 /uv /bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev
COPY src ./src
COPY mcp_servers ./mcp_servers
COPY configs ./configs
ENV PATH="/app/.venv/bin:$PATH" PYTHONUTF8=1 ASSISTANT_DB_PATH=/data/assistant.sqlite3 ASSISTANT_MODEL_CACHE=/data/models MCP_HOST=0.0.0.0
CMD ["python", "-m", "mcp_servers.hr_server.server", "--http"]
