FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.11.0 /uv /bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --extra postgres
COPY . .
ENV PATH="/app/.venv/bin:$PATH" PYTHONUTF8=1 ASSISTANT_DB_PATH=/data/assistant.sqlite3 ASSISTANT_MODEL_CACHE=/data/models
CMD ["uvicorn", "apps.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
