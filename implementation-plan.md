# Execution plan: production hardening on `claude-update`

## Context

`implementation-plan.md` currently lists broad production-readiness goals. Implementing all goals at once would be unsafe and too broad; many require provider/identity/storage decisions. Start with an end-to-end security/reliability slice that is provider-neutral and testable within this demo, then proceed to persistence/queue/infra after validating the baseline.

## Phase 1 — Secure demo foundations (implement now)

1. Make configuration environment-aware in `src/assistant/config/settings.py`: explicit environment, production checks for insecure defaults and strong MCP secret, bounded configurable limits.
2. Harden auth/session in `src/assistant/services/user.py`, `src/assistant/security/rbac.py`, `apps/api/main.py`, and `apps/api/middleware/auth.py`: configurable demo credentials, token expiry, constant-time comparison, configurable login rate limit, no silent process-local auth in production.
3. Harden approval lifecycle in `src/assistant/security/approval.py`, `src/assistant/graph/nodes/specialist.py`, `src/assistant/graph/nodes/approval_node.py`, `src/assistant/services/chat.py`: expiry and payload binding, reject stale/replayed approval, verify owner at resume, preserve the current demo flow.
4. Improve operational health/config in `apps/api/api/v1/health.py`, `apps/api/main.py`, `apps/api/middleware/request_context.py`: liveness/readiness distinction, CORS/config validation, request ID propagation.
5. Add unit and E2E tests for expiry, invalid/replayed approvals, token expiry, production unsafe configuration, and concurrent login limit behavior.

## Phase 2 — Central persistence and scale (follow-up)

- Introduce PostgreSQL application persistence/migrations and shared LangGraph checkpointer; Redis for distributed rate limiting and conversation locks.
- Add concurrency/idempotency tests with multiple API instances.

## Phase 3 — Document pipeline and MCP governance (follow-up)

- Queue-backed ingestion, object storage, production vector service, document versioning/deletion, robust MCP contracts and circuit breakers.

## Phase 4 — Operations and release engineering (follow-up)

- OpenTelemetry, dashboards/alerts/runbooks, security/load tests, SBOM/scanning, deployment promotion and rollback.

## Critical existing behavior to preserve

- Demo login accounts and password `demo123` continue working in local/test mode.
- E2E approvals still resume once and repeated decisions return an error.
- Do not pretend SQLite, demo fixtures, or the current Kubernetes manifests are production-ready.

## Verification

- Run the complete unittest suite and web build if frontend files change.
- Add focused tests for every new security contract.
- Run `git diff --check` and inspect the final diff; do not commit or push unless requested.
