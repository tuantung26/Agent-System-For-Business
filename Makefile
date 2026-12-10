.PHONY: setup api web test eval compose

setup:
	uv sync
	npm --prefix apps/web ci
api:
	uv run uvicorn apps.api.main:app --port 8000
web:
	npm --prefix apps/web run dev
test:
	uv run python -m unittest discover -s tests -v
eval:
	uv run python -m scripts.run_eval
compose:
	docker compose up --build
