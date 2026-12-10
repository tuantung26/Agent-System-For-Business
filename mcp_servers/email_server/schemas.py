from typing_extensions import TypedDict

from mcp_servers.shared.schemas import DemoAction


class Draft(TypedDict):
    to: str
    body: str


class SentDemo(DemoAction, Draft):
    pass
