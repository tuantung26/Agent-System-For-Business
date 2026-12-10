# Triển khai bản demo

## Local

[README](../README.md) hướng dẫn chạy Windows với hai terminal. MCP stdio mở tiến trình con khi cần gọi tool. API local khai báo CORS cho `http://localhost:3000`. Biến `ASSISTANT_WEB_ORIGIN` là origin API chấp nhận khi chạy giao diện ở địa chỉ khác. Đặt `NEXT_PUBLIC_API_URL` trước khi build web để trỏ về API tương ứng.

## Docker Compose

```shell
docker compose config
docker compose up --build
```

Mở `http://localhost:8080`. Nginx chuyển `/api/` tới FastAPI và tắt buffering cho SSE. Compose khởi động sáu tiến trình MCP HTTP riêng, một API, một web và PostgreSQL cho LangGraph. Các container demo dùng chung volume SQLite. API, PostgreSQL và MCP nằm trong mạng Compose.

Volume này cũng chứa chỉ mục Qdrant local và cache model ONNX. API, Document MCP và worker lần lượt mở chỉ mục qua khóa tệp. Khi cần nhiều máy truy cập chỉ mục, dùng Qdrant server với endpoint riêng.

Để nạp tài liệu mẫu qua worker riêng, chạy `docker compose run --rm worker /input/sample.txt --user mai`. Để mở Prometheus và Grafana, chạy `docker compose --profile monitoring up --build`. Prometheus ở cổng 9090, Grafana cổng 3001. Truy vấn `assistant_graph_events_total` để thấy bộ đếm từng loại SSE.

Nếu chạy PostgreSQL ngoài Compose, cài qua `uv sync --extra postgres` và đặt `ASSISTANT_POSTGRES_URL`. Lúc khởi động API chạy setup schema của LangGraph. Mỗi biến `ASSISTANT_MCP_<SERVER>_URL` là endpoint `/mcp` tương ứng. MCP Server và API dùng cùng `ASSISTANT_MCP_SECRET`.

## Kubernetes và Terraform

`infra/terraform/main.tf` khai báo namespace `enterprise-assistant` qua kubeconfig đã có. Các manifest Kubernetes minh họa API, web, Service, persistent volume, Ingress Nginx và HR MCP qua HTTP. Năm MCP còn lại dùng stdio trong API pod. Compose là ví dụ triển khai cả sáu server qua mạng.

Trước khi áp dụng manifest vào cluster demo, build và đưa ba image `enterprise-assistant-api:demo`, `enterprise-assistant-web:demo`, `enterprise-assistant-mcp:demo` vào cluster hoặc thay bằng image ở registry của bạn. Web image dùng build arg `NEXT_PUBLIC_API_URL=` để gọi cùng origin. Tạo Secret `assistant-secrets` gồm key `mcp-secret` và key `postgres-url` nếu muốn dùng Postgres có sẵn. Cluster cần storage class mặc định và Ingress Nginx. Trỏ `assistant.demo.local` tới địa chỉ Ingress.

Dùng `kubectl kustomize infra/kubernetes` để xem manifest đã ghép. Áp dụng bằng `kubectl apply -k infra/kubernetes -n enterprise-assistant`.

`ci.yaml` chạy kiểm thử và build web. `deploy.yaml` kiểm tra Compose và build các image khi chủ động chạy workflow. Hạ tầng mẫu dùng một API replica.
