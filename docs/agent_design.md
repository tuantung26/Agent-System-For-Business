# Thiết kế agent

Mỗi agent có ba phần dễ đọc. `agent.py` quyết định gọi tool nào và dựng câu trả lời từ dữ liệu có cấu trúc. `tools.py` định nghĩa allowlist. `prompt.py` ghi nhiệm vụ dự kiến của agent. Agent General dùng hướng dẫn này làm câu trả lời chào mặc định.

Supervisor dùng `configs/agents.yaml` để chọn một hoặc nhiều agent. Sau khi một node hoàn tất, agent quay về supervisor. Supervisor lấy phần tiếp theo từ hàng đợi cho đến khi chuyển sang node `final`. Câu hỏi về số ngày phép và chính sách cùng thuộc HR nên HR thực hiện cả hai tool call trong một lượt.

Agent Email xử lý cả lịch qua Calendar MCP. Agent General có tool giờ UTC chạy ngay trong backend. Mỗi lượt chat giới hạn tối đa sáu lần chạy agent và LangGraph có giới hạn đệ quy. LangGraph giữ tin nhắn theo `thread_id`. Định tuyến demo dựa vào tin nhắn hiện tại. Tóm tắt ba câu hỏi gần nhất nằm trong SQLite để minh họa memory dài hạn.

Có thể bật LLM bằng `ASSISTANT_LLM_URL`, `ASSISTANT_LLM_MODEL` và `ASSISTANT_LLM_KEY`. URL là đường dẫn gốc API OpenAI-compatible, ví dụ đường dẫn kết thúc bằng `/v1`. Supervisor dùng model cho câu hỏi mà quy tắc local chưa nhận diện được. Kết quả phải qua Pydantic trước khi chạy graph. Dữ liệu gửi tới nhà cung cấp là câu hỏi của lượt cần định tuyến.

Tài liệu tham khảo cho phần dừng và tiếp tục graph. [LangGraph Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)
