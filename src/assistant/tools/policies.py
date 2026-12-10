def validate_approval(tool, approval_id):
    if tool.approval and not approval_id:
        raise PermissionError("Tool cần phê duyệt trước khi thực thi.")
