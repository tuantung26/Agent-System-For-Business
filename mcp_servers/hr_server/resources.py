def register_resources(mcp):
    @mcp.resource("demo://hr/help")
    def help_page() -> str:
        return "Công cụ HR tra số dư phép, chính sách nghỉ phép và hồ sơ của người yêu cầu."
