# Agent System For Business
An end2end AI Agent System for business

## Enterprise Assistant Demo

Bản mẫu để đọc và chạy từng lớp trong [ARCHITECTURE.md](ARCHITECTURE.md). Next.js, FastAPI, LangGraph và MCP SDK chạy thật. Sáu agent dùng quy tắc đơn giản và dữ liệu giả để mỗi quyết định có thể lần ngược về code. Bạn có thể chạy toàn bộ luồng local mà không cần API key, Docker hay tài khoản công ty.

## Chạy trên Windows

Cần Python 3.12, uv và Node.js 20.9 trở lên. Từ thư mục dự án, mở hai cửa sổ PowerShell.

Lần khởi động API đầu tiên tải tokenizer và trọng số ONNX của `multilingual-e5-small` (khoảng 135 MB) vào `.demo/models/`. Sau đó model chạy trên CPU, có thể dùng cache khi offline.

**Cửa sổ 1 — API**

```powershell
uv sync --locked --python 3.12
.\.venv\Scripts\python.exe -m uvicorn apps.api.main:app --port 8000
```

Nếu `uv` chưa có trong PATH trên máy này, dùng `& "$env:USERPROFILE\.local\bin\uv.exe" sync --locked --python 3.12`.

**Cửa sổ 2 — Web**

```powershell
npm.cmd --prefix apps/web ci
npm.cmd --prefix apps/web run dev
```

Mở [giao diện chat](http://localhost:3000) hoặc [Swagger của API](http://localhost:8000/docs). Ba tài khoản mẫu dùng mật khẩu `demo123`.

| Tài khoản | Tenant | Phòng ban | Vai trò |
| --- | --- | --- | --- |
| `mai` | ACME | HR | Quản trị, gồm báo cáo, email và nhật ký |
| `an` | ACME | IT | Nhân viên |
| `linh` | Orbit | OPS | Nhân viên ở tenant riêng |

## Thử theo thứ tự

| Câu hỏi hoặc thao tác | Bạn sẽ thấy |
| --- | --- |
| Tôi còn bao nhiêu ngày phép và chính sách nghỉ phép ra sao? | HR gọi hai tool qua MCP, rồi LangGraph tổng hợp |
| VPN bị lỗi, tôi cần làm gì? | IT tra hướng dẫn |
| Tra tài liệu về làm việc từ xa | RAG trả đoạn liên quan và trích dẫn. Đổi sang Linh để thấy tài liệu tenant khác |
| WFH mấy ngày một tuần? | Qdrant tìm cẩm nang theo ngữ nghĩa dù tài liệu dùng cụm “làm việc từ xa” |
| Tải tệp `.txt` hoặc `.md` rồi hỏi `Tra tài liệu: từ_khóa_trong_tệp` | Từ tài liệu qua chia đoạn, lập chỉ mục và truy xuất |
| Gửi email: Tôi đã đọc cẩm nang | Graph dừng để duyệt. Email mô phỏng chỉ ghi vào SQLite |
| Tạo ticket: VPN không kết nối | IT dừng để duyệt trước khi tạo ticket demo |
| Tạo lịch: Họp nhóm, rồi hỏi `Xem lịch` sau khi duyệt | Calendar MCP lưu và tra sự kiện của bạn |
| Xem báo cáo hoạt động | Data đọc báo cáo cố định với kết nối SQLite chỉ đọc |
| Bây giờ là mấy giờ? | General dùng tool nội bộ |
| Xem ngày phép và báo cáo | Hai agent lần lượt chạy trong cùng hội thoại |

## Đọc code theo một lượt chat

1. [Chat UI](apps/web/app/chat/page.jsx) gọi [API chat](apps/api/api/v1/chat.py). API xác thực người dùng và kiểm tra quyền sở hữu hội thoại.
2. [ChatService](src/assistant/services/chat.py) gửi câu hỏi vào [graph](src/assistant/graph/builder.py) và stream sự kiện SSE.
3. [Supervisor](src/assistant/graph/nodes/supervisor.py) chọn agent theo [từ khóa](configs/agents.yaml). Đọc [HR agent](src/assistant/agents/hr/agent.py) để thấy cách chọn và tổng hợp hai tool.
4. [MCP executor](src/assistant/mcp_client/executor.py) lọc tool và quyền, ký danh tính rồi gọi [HR MCP tools](mcp_servers/hr_server/tools.py). Các tool gọi nghiệp vụ giả trong [HR service](mcp_servers/hr_server/services.py).
5. [Approval node](src/assistant/graph/nodes/approval_node.py) dùng `interrupt()` để tạm dừng. API phê duyệt tiếp tục checkpoint bằng `Command(resume=...)`.
6. [RAG retriever](src/assistant/rag/retriever.py) dùng [multilingual-e5-small](src/assistant/rag/embeddings.py) để mã hóa câu hỏi. [Qdrant local](src/assistant/rag/vector_store.py) tìm đoạn gần nhất trong những tài liệu người dùng được phép đọc. [Audit repository](src/assistant/repositories/audit.py) ghi tên tool và kết quả thực thi.

Bản đối chiếu toàn bộ hệ thống nằm trong [docs/architecture.md](docs/architecture.md). Đọc thêm [thiết kế agent](docs/agent_design.md), [hợp đồng MCP](docs/mcp_contracts.md), [bảo mật](docs/security.md) và [triển khai](docs/deployment.md).

## Kiểm tra và công cụ học

```powershell
.\.venv\Scripts\python.exe -m scripts.bootstrap
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m scripts.run_eval
.\.venv\Scripts\python.exe -m scripts.index_documents tests/evaluation/datasets/sample.txt --user mai
npm.cmd --prefix apps/web run build
```

Local dùng SQLite trong `.demo/` cho tài liệu, metadata hội thoại, audit và hành động mô phỏng. Checkpoint và token phiên nằm trong bộ nhớ. Khi khởi động lại, đăng nhập lại để tiếp tục thử. Cấu hình Docker Compose dùng PostgreSQL cho checkpoint và Streamable HTTP cho sáu MCP server.

Vector được lưu ở `.demo/assistant.qdrant/`. API tự lập chỉ mục những đoạn đã có trong SQLite khi nâng cấp. Tài liệu mới được lập chỉ mục khi tải lên.
