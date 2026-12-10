# Hợp đồng MCP

| Server | Tool |
| --- | --- |
| HR | `get_leave_balance`, `get_leave_policy`, `get_employee_profile` |
| IT | `search_it_knowledge`, `get_ticket_status`, `create_ticket` |
| Document | `search_documents`, `get_document`, `list_documents` |
| Database | `get_schema`, `get_report`, `execute_readonly_query` |
| Email | `search_emails`, `draft_email`, `send_email` |
| Calendar | `list_events`, `create_event` |

`scripts.bootstrap` khám phá các schema qua `list_tools` và đối chiếu với `configs/tools.yaml`. Server HR và Document có thêm resource `demo://hr/help` và `demo://documents/help`.

Backend local mở phiên stdio bằng Python SDK. Docker Compose dùng Streamable HTTP trong mạng riêng. `MCP Client → call_tool → MCP Server` có timeout 20 giây. Kết quả dùng structured content hoặc JSON trong text block của SDK v1.

Mỗi tool nhận `actor` có chữ ký. Các thao tác ghi nhận thêm `action_id` và chữ ký khớp với tool cùng nội dung mà người dùng đã duyệt. Tài khoản, tenant và quyền được đọc ở phía server. `execute_readonly_query` nhận tên báo cáo đã định nghĩa, dùng SQL tham số hóa và SQLite mở ở chế độ chỉ đọc.

Tài liệu tham khảo cho transport và tool schema. [MCP Python SDK v1](https://github.com/modelcontextprotocol/python-sdk/tree/v1.x)
