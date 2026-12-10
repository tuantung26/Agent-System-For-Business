from mcp_servers.shared.clients.database import readonly_connection
from .query_guard import QUERIES


def run_query(report, tenant):
    if report not in QUERIES:
        raise ValueError("Báo cáo không tồn tại.")
    with readonly_connection() as connection:
        connection.set_progress_handler(lambda: 1, 100_000)
        return connection.execute(QUERIES[report], (tenant,)).fetchone()[0]
