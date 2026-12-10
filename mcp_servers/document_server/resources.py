def register_resources(mcp):
    @mcp.resource("demo://documents/help")
    def help_page() -> str:
        return "Tài liệu được giới hạn theo tenant và quyền chia sẻ của người tải lên."
