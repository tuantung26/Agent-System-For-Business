# Đối chiếu với blueprint

[ARCHITECTURE.md ở thư mục gốc](../ARCHITECTURE.md) mô tả kiến trúc đích. Bản demo giữ các lớp sau để bạn mở file theo cùng thứ tự khi lần luồng.

```mermaid
flowchart LR
  Web["Next.js"] --> API["FastAPI"]
  API --> Service["ChatService"]
  Service --> Context["Context và quyền"]
  Context --> Graph["LangGraph Supervisor"]
  Graph --> Agent["Agent"]
  Agent --> Policy["Tool Registry + RBAC"]
  Policy --> MCP["MCP Client"]
  MCP --> Server["MCP Server"]
  Server --> DB["Dữ liệu mẫu / SQLite"]
  Server --> Vector["Qdrant local cho tài liệu"]
  Graph <--> State["InMemorySaver / PostgreSQL"]
  Agent --> Approval["Interrupt khi cần duyệt"]
  Approval --> Graph
```

| Nhánh trong blueprint | Vai trò trong demo |
| --- | --- |
| `apps/api` | Auth bearer, request ID, giới hạn đăng nhập, xử lý lỗi, health, người dùng, chat/SSE, hội thoại, tài liệu, duyệt và audit |
| `apps/web` | Login, chat, lịch sử, upload, duyệt và màn hình quản trị |
| `src/assistant/config`, `configs` | Từ khóa agent, mô hình, registry tools, quyền và endpoint MCP |
| `src/assistant/graph`, `agents` | Shared state, conditional edges, 6 agent, supervisor, giới hạn vòng lặp, approval, final response |
| `tools`, `mcp_client` | Allowlist theo agent, kiểm quyền, discovery, kết nối, chuẩn hóa kết quả và giới hạn thời gian |
| `mcp_servers` | HR, IT, Document, Database, Email, Calendar. Mỗi server có thể chạy thành một tiến trình |
| `rag` | Loader UTF-8, chia đoạn, embedding đa ngôn ngữ qua ONNX, Qdrant local và trích dẫn |
| `memory`, `repositories`, `db` | Tin nhắn ở checkpoint, SQLite lưu metadata và tóm tắt, truy cập qua repository và migration |
| `llm` | Factory và client OpenAI-compatible tùy chọn. Pydantic xác thực JSON chọn agent |
| `security`, `services` | Danh tính, quyền, phạm vi tenant, ký yêu cầu MCP, luồng nghiệp vụ |
| `workers`, `scripts` | Nạp và lập chỉ mục tài liệu theo lô từ tiến trình riêng, seed, bootstrap, evaluation |
| `observability` | Log node theo request ID, audit, bộ đếm Prometheus, dataset đánh giá |
| `tests` | Unit, integration, E2E qua API, security và evaluation |
| `infra` | Docker, Compose, Nginx, Kubernetes, Terraform, Prometheus và Grafana |
| `.github/workflows` | CI kiểm tra Python và build Next.js. Workflow thủ công để build image triển khai |

## Chỗ thay thế khi làm bản thật

| Trong demo | Trong production |
| --- | --- |
| Tài khoản mẫu và token trong tiến trình | Keycloak hoặc Entra ID qua OIDC, kiểm tra issuer, audience và scopes |
| SQLite cho tài liệu, audit, hành động và tóm tắt | PostgreSQL cho dữ liệu ứng dụng và ORM/migrations, object storage cho tệp |
| MemorySaver mặc định. Compose bật AsyncPostgresSaver | Checkpointer PostgreSQL và cơ chế khóa hội thoại qua nhiều replica |
| `multilingual-e5-small` và Qdrant local | Qdrant server hoặc pgvector, giữ bộ lọc ACL ở truy vấn |
| CLI worker lập chỉ mục từng tệp | Redis với Celery hoặc Arq, gửi job qua queue, retry theo ID |
| Log theo request ID, Prometheus và eval | OpenTelemetry hoặc LangSmith, dashboard và bộ eval có dữ liệu đã ẩn danh |
| MCP đọc dữ liệu mẫu. Tác vụ ghi lưu bản ghi mô phỏng | Tích hợp HR API, dịch vụ ticket, email, lịch và data warehouse qua tài khoản theo scope |
