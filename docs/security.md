# Bảo mật của bản mẫu

FastAPI cấp bearer token ngẫu nhiên sau khi đăng nhập bằng tài khoản mẫu. Backend xác định người dùng từ token. Mọi lần đọc hội thoại và gửi duyệt đều kiểm tra chủ sở hữu và tenant. API audit chỉ dành cho quản trị trong tenant của họ. SQLite áp dụng điều kiện tenant và quyền tài liệu trước khi RAG xếp hạng đoạn.

Chủ tài liệu chọn phạm vi chia sẻ khi tải lên: cá nhân, cùng phòng ban hoặc toàn tenant. Hai phòng ban trùng tên ở hai tenant vẫn có dữ liệu riêng.

Trong mỗi lần truy xuất, SQLite lọc quyền và cung cấp danh sách ID đoạn. Qdrant chỉ xếp hạng các ID này. Quá trình tạo vector từ truy vấn và tài liệu chạy local qua ONNX Runtime.

Backend kiểm tra allowlist theo agent và vai trò, rồi ký danh tính cho tool. MCP kiểm tra chữ ký và quyền lại. Tool ghi yêu cầu chữ ký riêng theo tool, ID duyệt và nội dung. Sau khi duyệt, LangGraph kiểm tra quyền của người dùng hiện tại trước khi thực thi. ID hành động giúp ghi mô phỏng một lần. Nhật ký lưu tài khoản, tên tool, trạng thái và thời gian.

RAG trả đoạn tài liệu dưới dạng trích dẫn. Nội dung tài liệu và kết quả tool được xử lý như dữ liệu. Chúng không quyết định tool hoặc quyền. Ở chế độ LLM tùy chọn, chỉ Supervisor có thể gửi câu hỏi để nhận danh sách agent đã được kiểm tra kiểu.

Dữ liệu mẫu và mật khẩu chung là dành cho local. Với môi trường thật, thay phiên mẫu bằng OIDC, lấy secret từ secret manager, cô lập mạng MCP, dùng TLS và credential theo scope, bổ sung nhiều lớp bảo vệ dữ liệu và thiết lập thời gian lưu log. Với nhiều replica, cần khóa phân tán và lưu phiên tập trung.
