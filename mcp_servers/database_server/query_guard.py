# The caller supplies a report key. Only server-owned SQL can run.
QUERIES = {
    "activity": "SELECT COUNT(*) AS total FROM demo_actions WHERE tenant = ?",
}
