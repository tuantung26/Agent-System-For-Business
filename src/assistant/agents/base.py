from dataclasses import dataclass
from typing import Callable, TypedDict


class ToolCall(TypedDict):
    name: str
    arguments: dict[str, str]


def call(name: str, **arguments: str) -> ToolCall:
    return {"name": name, "arguments": arguments}


@dataclass(frozen=True)
class Agent:
    tools: set[str]
    plan: Callable[[str], list[ToolCall]]
    reply: Callable[[list[dict]], str]
