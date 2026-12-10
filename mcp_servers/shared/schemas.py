from typing import Literal
from typing_extensions import TypedDict


class DemoAction(TypedDict):
    id: str
    status: Literal["simulated"]
