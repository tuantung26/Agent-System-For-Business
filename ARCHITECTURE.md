# Enterprise AI Assistant — System Architecture

> LangGraph · Multi-Agent · Tool Calling · MCP · RAG

## 1. Kiến trúc tổng thể

Kiến trúc đề xuất: Modular Monolith cho backend và orchestration, Microservices cho MCP servers. Đây là blueprint, không phải cấu trúc bắt buộc của framework.

```mermaid
flowchart TD
    UI[React / Next.js] --> API[FastAPI: Auth, RBAC, SSE]
    API --> S[LangGraph Supervisor]
    S --> HR[HR Agent] & IT[IT Agent] & RAG[RAG Agent] & DATA[Data Agent] & EMAIL[Email Agent] & GEN[General Agent]
    HR & IT & RAG & DATA & EMAIL --> T[Tool Registry / MCP Client]
    T --> M1[HR MCP] & M2[IT MCP] & M3[Document MCP] & M4[Database MCP] & M5[Email MCP] & M6[Calendar MCP]
    M1 & M2 & M3 & M4 & M5 & M6 --> DB[Internal APIs / Database / Storage]
    S <--> CP[PostgreSQL Checkpointer]
    M3 --> V[Vector DB]
```

LangGraph quyết định Agent nào làm gì và khi nào; MCP cung cấp khả năng truy cập hệ thống bên ngoài có kiểm soát. Frontend quản lý chat, lịch sử, upload và approval. Backend xác thực, quản lý request và streaming. Knowledge base cung cấp RAG; persistence lưu state và hội thoại; observability theo dõi hoạt động.

## 2. Cấu trúc toàn bộ repository

```text
enterprise-ai-assistant/
├── apps/
│   ├── api/
│   │   ├── main.py
│   │   ├── dependencies.py
│   │   ├── api/v1/
│   │   │   ├── router.py
│   │   │   ├── chat.py
│   │   │   ├── conversations.py
│   │   │   ├── documents.py
│   │   │   ├── approvals.py
│   │   │   ├── users.py
│   │   │   ├── admin.py
│   │   │   └── health.py
│   │   ├── middleware/
│   │   │   ├── auth.py
│   │   │   ├── request_context.py
│   │   │   ├── rate_limit.py
│   │   │   └── error_handler.py
│   │   └── schemas/
│   │       ├── chat.py
│   │       ├── agent.py
│   │       ├── tool.py
│   │       └── document.py
│   └── web/
│       ├── app/
│       │   ├── chat/
│       │   ├── login/
│       │   └── admin/
│       ├── components/
│       │   ├── chat/
│       │   ├── sidebar/
│       │   ├── approval/
│       │   └── upload/
│       ├── hooks/
│       ├── lib/
│       └── package.json
├── src/assistant/
│   ├── config/
│   │   ├── settings.py
│   │   ├── logging.py
│   │   ├── models.py
│   │   └── mcp_servers.py
│   ├── graph/
│   │   ├── builder.py
│   │   ├── state.py
│   │   ├── routing.py
│   │   ├── edges.py
│   │   ├── checkpointer.py
│   │   └── nodes/
│   │       ├── supervisor.py
│   │       ├── hr_node.py
│   │       ├── it_node.py
│   │       ├── rag_node.py
│   │       ├── data_node.py
│   │       ├── email_node.py
│   │       ├── general_node.py
│   │       ├── approval_node.py
│   │       └── final_response.py
│   ├── agents/
│   │   ├── base.py
│   │   ├── supervisor/
│   │   │   ├── agent.py
│   │   │   ├── prompt.py
│   │   │   └── schemas.py
│   │   ├── hr/
│   │   │   ├── agent.py
│   │   │   ├── prompt.py
│   │   │   └── tools.py
│   │   ├── it/
│   │   │   ├── agent.py
│   │   │   ├── prompt.py
│   │   │   └── tools.py
│   │   ├── rag/
│   │   │   ├── agent.py
│   │   │   ├── prompt.py
│   │   │   └── tools.py
│   │   ├── data/
│   │   │   ├── agent.py
│   │   │   ├── prompt.py
│   │   │   └── tools.py
│   │   ├── email/
│   │   │   ├── agent.py
│   │   │   ├── prompt.py
│   │   │   └── tools.py
│   │   ├── general/
│   │   │   ├── agent.py
│   │   │   ├── prompt.py
│   │   │   └── tools.py
│   ├── tools/
│   │   ├── registry.py
│   │   ├── loader.py
│   │   ├── filters.py
│   │   ├── local_tools.py
│   │   └── policies.py
│   ├── mcp_client/
│   │   ├── manager.py
│   │   ├── connections.py
│   │   ├── discovery.py
│   │   ├── adapter.py
│   │   └── executor.py
│   ├── rag/
│   │   ├── ingestion.py
│   │   ├── loaders.py
│   │   ├── chunking.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   ├── reranker.py
│   │   └── citations.py
│   ├── memory/
│   │   ├── conversation.py
│   │   ├── store.py
│   │   └── summarizer.py
│   ├── llm/
│   │   ├── factory.py
│   │   ├── providers.py
│   │   └── structured_output.py
│   ├── security/
│   │   ├── rbac.py
│   │   ├── permissions.py
│   │   ├── approval.py
│   │   ├── tenant_scope.py
│   │   └── secrets.py
│   ├── services/
│   │   ├── chat.py
│   │   ├── conversation.py
│   │   ├── document.py
│   │   ├── user.py
│   │   └── audit.py
│   ├── repositories/
│   │   ├── conversation.py
│   │   ├── document.py
│   │   ├── user.py
│   │   └── audit.py
│   ├── db/
│   │   ├── session.py
│   │   ├── models.py
│   │   └── migrations/
│   │       ├── env.py
│   │       └── versions/
│   ├── observability/
│   │   ├── tracing.py
│   │   ├── metrics.py
│   │   └── evaluation.py
│   └── workers/
│       ├── tasks.py
│       └── document_ingestion.py
├── mcp_servers/
│   ├── shared/
│   │   ├── auth.py
│   │   ├── logging.py
│   │   ├── errors.py
│   │   ├── schemas.py
│   │   └── clients/
│   │       ├── http.py
│   │       └── database.py
│   ├── hr_server/
│   │   ├── server.py
│   │   ├── tools.py
│   │   ├── resources.py
│   │   ├── services.py
│   │   ├── schemas.py
│   │   └── config.py
│   ├── database_server/
│   │   ├── server.py
│   │   ├── tools.py
│   │   ├── query_guard.py
│   │   ├── connection.py
│   │   ├── schemas.py
│   │   └── config.py
│   ├── document_server/
│   │   ├── server.py
│   │   ├── tools.py
│   │   ├── resources.py
│   │   ├── storage.py
│   │   └── config.py
│   ├── email_server/
│   │   ├── server.py
│   │   ├── tools.py
│   │   ├── client.py
│   │   ├── schemas.py
│   │   └── config.py
│   ├── calendar_server/
│   │   ├── server.py
│   │   ├── tools.py
│   │   ├── client.py
│   │   ├── schemas.py
│   │   └── config.py
│   ├── it_server/
│   │   ├── server.py
│   │   ├── tools.py
│   │   ├── client.py
│   │   ├── schemas.py
│   │   └── config.py
├── infra/
│   ├── docker/
│   │   ├── api.Dockerfile
│   │   ├── web.Dockerfile
│   │   ├── worker.Dockerfile
│   │   └── mcp.Dockerfile
│   ├── nginx/nginx.conf
│   ├── kubernetes/
│   │   ├── api-deployment.yaml
│   │   ├── mcp-deployment.yaml
│   │   └── ingress.yaml
│   ├── terraform/
│   └── monitoring/
│       ├── prometheus.yml
│       └── grafana/
├── tests/
│   ├── conftest.py
│   ├── unit/
│   │   ├── test_routing.py
│   │   ├── test_agents.py
│   │   └── test_permissions.py
│   ├── integration/
│   │   ├── test_graph.py
│   │   ├── test_mcp.py
│   │   └── test_rag.py
│   ├── e2e/test_chat_flow.py
│   ├── security/test_tool_authorization.py
│   └── evaluation/
│       ├── datasets/
│       └── test_agent_quality.py
├── scripts/
│   ├── bootstrap.py
│   ├── seed_db.py
│   ├── index_documents.py
│   └── run_eval.py
├── docs/
│   ├── architecture.md
│   ├── agent_design.md
│   ├── mcp_contracts.md
│   ├── security.md
│   └── deployment.md
├── configs/
│   ├── agents.yaml
│   ├── tools.yaml
│   ├── models.yaml
│   └── permissions.yaml
├── .github/workflows/
│   ├── ci.yaml
│   └── deploy.yaml
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
├── docker-compose.yml
├── Makefile
└── README.md
```

Bổ sung `__init__.py` cho các Python packages cần thiết. Không lặp lại chúng trong cây để dễ đọc.

## 3. Chức năng các thành phần và file

| Thành phần / file | Chức năng |
|---|---|
| apps/api/main.py | Khởi tạo FastAPI và lifecycle |
| api/v1/router.py | Tập hợp endpoints |
| chat.py | Chat và streaming |
| conversations.py | Quản lý hội thoại |
| documents.py | Upload, quản lý tài liệu |
| approvals.py | Tiếp nhận phê duyệt |
| users.py, admin.py, health.py | Người dùng, quản trị, health checks |
| middleware/ | Auth, request context, rate limit, xử lý lỗi |
| schemas/ | Validation request/response |
| dependencies.py | Dependency injection |
| apps/web/ | Chat UI, login, admin, upload, approval |
| config/ | Settings, logging, models, MCP endpoints |
| graph/builder.py | Tạo StateGraph, nodes, edges và compile |
| graph/state.py | State dùng chung |
| graph/routing.py, edges.py | Conditional routing và transitions |
| graph/checkpointer.py | Lưu và khôi phục workflow |
| graph/nodes/ | Wrappers cho agents, approval, final response |
| agents/base.py | Interface chung |
| agents/*/agent.py | Reasoning và tool-calling loop |
| agents/*/prompt.py | Instructions riêng từng agent |
| agents/*/tools.py | Chọn tools được phép sử dụng |
| agents/supervisor/schemas.py | Structured routing output |
| tools/registry.py | Registry tools |
| tools/loader.py, filters.py | Load và lọc tools |
| tools/local_tools.py | Tools chạy trong backend |
| tools/policies.py | Chính sách thực thi |
| mcp_client/manager.py | Vòng đời MCP clients |
| mcp_client/connections.py | Transport, connection settings |
| mcp_client/discovery.py | Khám phá tool schemas |
| mcp_client/adapter.py | Chuyển MCP tools thành LangChain tools |
| mcp_client/executor.py | Thực thi, timeout, error handling |
| rag/ingestion.py, loaders.py | Đọc và ingest tài liệu |
| rag/chunking.py, embeddings.py | Chia đoạn, tạo vector |
| rag/vector_store.py | Lưu vector và metadata |
| rag/retriever.py, reranker.py | Truy xuất, xếp hạng |
| rag/citations.py | Trích dẫn nguồn |
| memory/ | Hội thoại, long-term store, tóm tắt |
| llm/ | Model factory, providers, structured output |
| security/rbac.py, permissions.py | Kiểm tra quyền |
| security/approval.py | Human approval |
| security/tenant_scope.py, secrets.py | Tenant isolation và secrets |
| services/ | Business logic chat, document, user, audit |
| repositories/ | Data access layer |
| db/ | Session, ORM models, migrations |
| observability/ | Tracing, metrics, evaluation |
| workers/ | Background tasks và document ingestion |
| mcp_servers/*/server.py | Khởi tạo MCP server |
| mcp_servers/*/tools.py | Triển khai MCP tools |
| resources.py | MCP resources |
| services.py, client.py | Nghiệp vụ và kết nối hệ thống ngoài |
| query_guard.py | Kiểm soát SQL read-only |
| connection.py, storage.py | Database / object storage |
| infra/ | Docker, reverse proxy, Kubernetes, Terraform, monitoring |
| tests/ | Unit, integration, E2E, security, evaluation |
| scripts/ | Bootstrap, seed, indexing, evaluation |
| configs/ | YAML cấu hình agents, tools, models, permissions |
| .github/workflows/ | CI/CD |
| pyproject.toml, uv.lock | Dependencies và lockfile |
| .env.example | Mẫu biến môi trường, không chứa secrets thật |
| docker-compose.yml, Makefile | Khởi chạy và quản trị local |

`agents/hr/tools.py` chỉ chọn tools HR Agent được sử dụng; `mcp_servers/hr_server/tools.py` thực sự triển khai chức năng nghiệp vụ. Agent không cần biết database là SQL Server, PostgreSQL hay REST API.

## 4. LangGraph Multi-Agent — Supervisor Pattern

```mermaid
flowchart TD
    START --> C[Context and Permission]
    C --> S[Supervisor]
    S --> HR[HR Agent] & IT[IT Agent] & RAG[RAG Agent] & DATA[Data Agent] & EMAIL[Email Agent] & GEN[General Agent]
    HR & IT & RAG & DATA & EMAIL & GEN --> S
    S --> F[Final Response]
    F --> END
```

### 4.1. graph/state.py

```python
from typing import Annotated, TypedDict
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage

class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    user_id: str
    tenant_id: str
    thread_id: str
    current_agent: str
    task: str
    agent_results: dict
    iteration_count: int
    final_answer: str | None
```

Identity và permissions phải lấy từ backend đã xác thực, không tin giá trị do LLM hoặc client tự cung cấp.

### 4.2. graph/builder.py

```python
from langgraph.graph import StateGraph, START, END
from .state import AgentState

def build_graph(supervisor_node, hr_node, rag_node, it_node,
                final_node, checkpointer):
    graph = StateGraph(AgentState)
    graph.add_node("supervisor", supervisor_node)
    graph.add_node("hr", hr_node)
    graph.add_node("rag", rag_node)
    graph.add_node("it", it_node)
    graph.add_node("final", final_node)
    graph.add_edge(START, "supervisor")

    def route(state: AgentState):
        return state["current_agent"]

    graph.add_conditional_edges("supervisor", route, {
        "hr": "hr", "rag": "rag", "it": "it", "final": "final"
    })
    for agent in ["hr", "rag", "it"]:
        graph.add_edge(agent, "supervisor")
    graph.add_edge("final", END)
    return graph.compile(checkpointer=checkpointer)
```

Skeleton chỉ minh họa ba agents. Cần triển khai nodes, giới hạn iteration/recursion, xử lý lỗi, approval và bổ sung các agents còn lại. Production có thể dùng AsyncPostgresSaver thay cho memory-only checkpoint.

## 5. MCP Server

Mỗi server có thể deploy độc lập. MCP hỗ trợ tools, resources, prompts và transport stdio hoặc Streamable HTTP. Với remote services, chọn Streamable HTTP.

### 5.1. hr_server/server.py

Ví dụ dưới đây tách đăng ký tools thành hàm để tránh circular import và khởi tạo hai MCP instances khi chạy module.

```python
from mcp.server.fastmcp import FastMCP
from .tools import register_tools

mcp = FastMCP("HR Internal Server", stateless_http=True, json_response=True)
register_tools(mcp)

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
```

### 5.2. hr_server/tools.py

```python
from .services import HRService

def register_tools(mcp):
    hr_service = HRService()

    @mcp.tool()
    async def get_leave_balance(employee_id: str) -> dict:
        """Get the remaining leave days of an employee."""
        return await hr_service.get_leave_balance(employee_id)

    @mcp.tool()
    async def get_leave_policy() -> str:
        """Retrieve company leave policy."""
        return await hr_service.get_leave_policy()
```

`services.py` chứa nghiệp vụ truy cập HR API/database. Đây là code minh họa, chưa có HRService thực tế hay authentication. Server phải xác thực caller và kiểm tra quyền với employee_id trước khi trả dữ liệu.

### 5.3. MCP Client và tool calling

```mermaid
sequenceDiagram
    participant A as HR Agent
    participant T as Tool Registry
    participant C as MCP Client
    participant M as HR MCP Server
    participant H as HR Service / DB
    A->>T: get_leave_balance
    T->>C: Authorized tool invocation
    C->>M: call_tool
    M->>H: Authorized query
    H-->>M: Data
    M-->>C: MCP result
    C-->>A: Tool result
```

Có thể sử dụng `langchain-mcp-adapters` để chuyển MCP tools thành LangChain-compatible tools và đưa vào tool-calling loop của agents.

## 6. Phân chia tools

| Agent | MCP Server | Tools ví dụ |
|---|---|---|
| HR | HR MCP | get_leave_balance, get_employee_profile, get_leave_policy |
| IT | IT MCP | create_ticket, get_ticket_status, search_it_knowledge |
| RAG | Document MCP | search_documents, get_document, list_documents |
| Data | Database MCP | get_schema, execute_readonly_query, get_report |
| Email | Email MCP | search_emails, draft_email, send_email |
| Calendar (có thể bổ sung) | Calendar MCP | list_events, create_event |
| General | Không bắt buộc MCP | Hội thoại chung |

Không cấp mọi tools cho mọi agents. Hành động ghi dữ liệu như send_email, update_employee_profile, delete_document nên có human approval theo chính sách.

## 7. Luồng xử lý request

Ví dụ: “Tôi còn bao nhiêu ngày phép và chính sách nghỉ phép của công ty như thế nào?”

1. Frontend gửi request tới FastAPI. Backend xác thực user_id, tenant_id, roles và thread_id.
2. LangGraph tải conversation state từ checkpointer.
3. Supervisor nhận diện hai tác vụ: số ngày phép và chính sách.
4. HR Agent gọi get_leave_balance và get_leave_policy.
5. MCP Server xác thực, kiểm tra quyền, thực thi và trả structured result.
6. Supervisor tổng hợp, xử lý dữ liệu thiếu hoặc lỗi.
7. Backend stream kết quả về frontend, lưu checkpoint và audit logs.

## 8. Production stack

| Thành phần | Công nghệ | Mục đích |
|---|---|---|
| Backend | FastAPI | API, streaming |
| Orchestration | LangGraph | Multi-agent workflows |
| LLM | OpenAI / vLLM | Reasoning, tool calling |
| MCP | Python MCP SDK | Tool interfaces |
| Database | PostgreSQL | Users, sessions, metadata |
| Checkpointer | LangGraph Postgres | Persistent graph state |
| Cache / Queue | Redis | Cache, job queue |
| Vector DB | pgvector / Qdrant | Retrieval |
| Background jobs | Celery / Arq | Document ingestion |
| Authentication | Keycloak / Entra ID | SSO, OAuth/OIDC |
| Observability | LangSmith / OpenTelemetry | Tracing, debugging |
| Deployment | Docker Compose / Kubernetes | Container orchestration |

### Security requirements

- Document-level ACL, quyền theo phòng ban, tenant isolation.
- Xác thực access token và kiểm tra scopes ngay tại MCP Server.
- Không dùng prompt như một security boundary.
- Audit tool calls, bảo vệ secrets và tránh ghi dữ liệu nhạy cảm vào logs.
- Chống prompt injection từ tài liệu và tool outputs.
- Database tools dùng tài khoản read-only, giới hạn truy vấn và thời gian chạy.
- Human approval trước hành động nhạy cảm; kiểm tra lại quyền khi thực thi.

## 9. Lộ trình triển khai

| Phase | Phạm vi |
|---|---|
| 1 — MVP | FastAPI, Supervisor, 2–3 Agents, 1–2 MCP Servers, PostgreSQL checkpoint, auth cơ bản |
| 2 — Internal Production | SSO, RBAC, RAG với ACL, approval, audit, monitoring, integration tests |
| 3 — Enterprise Scale | MCP services độc lập, worker queues, autoscaling, Kubernetes, multi-tenancy, evaluation, disaster recovery |

## 10. Kết luận

- `graph/`: quyết định luồng xử lý.
- `agents/`: reasoning và nhiệm vụ chuyên biệt.
- `mcp_servers/`: thực thi nghiệp vụ và kết nối hệ thống nội bộ.

Cấu trúc giúp mở rộng agents và MCP servers mà không phải viết lại toàn bộ hệ thống. Việc bổ sung agent vẫn cần đăng ký routing hoặc cấu hình tương ứng. Các lựa chọn công nghệ là đề xuất, cần điều chỉnh theo hạ tầng, dữ liệu và yêu cầu bảo mật thực tế. Code mẫu chưa được kiểm thử như một ứng dụng hoàn chỉnh.

### Tài liệu tham khảo chính thức

- [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangChain MCP integration](https://docs.langchain.com/oss/python/langchain/mcp)
- [MCP specification](https://modelcontextprotocol.io/)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
