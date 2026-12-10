import json


def unpack_result(result):
    if result.isError:
        raise RuntimeError("MCP báo lỗi khi thực thi tool.")
    if result.structuredContent is not None:
        return result.structuredContent
    # Some MCP v1 tools return JSON in a text content block.
    if len(result.content) == 1 and result.content[0].type == "text":
        data = json.loads(result.content[0].text)
        if isinstance(data, dict):
            return data
    raise RuntimeError("MCP không trả về kết quả hợp lệ.")
