from typing import Literal
from typing_extensions import TypedDict


class TicketStatus(TypedDict):
    status: Literal["open", "unknown"]
    id: str
