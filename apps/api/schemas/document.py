from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Upload(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    title: str = Field(min_length=1, max_length=120)
    text: str = Field(min_length=1, max_length=30_000)
    visibility: Literal["private", "department", "tenant"] = "private"
