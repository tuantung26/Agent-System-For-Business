FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.11.0 /uv /bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev
COPY src ./src
COPY configs ./configs
COPY scripts ./scripts
ENV PATH="/app/.venv/bin:$PATH" PYTHONUTF8=1 ASSISTANT_DB_PATH=/data/assistant.sqlite3 ASSISTANT_MODEL_CACHE=/data/models
ENTRYPOINT ["python", "-m", "scripts.index_documents"]
