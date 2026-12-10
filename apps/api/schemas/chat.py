from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, StrictBool

from .tool import ApprovalPreview


class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    thread_id: UUID
    message: str = Field(min_length=1, max_length=3000)


class Decision(BaseModel):
    model_config = ConfigDict(extra="forbid")

    thread_id: UUID
    approval_id: str = Field(min_length=36, max_length=36)
    approved: StrictBool


class Login(BaseModel):
    username: str = Field(min_length=1, max_length=40)
    password: str = Field(min_length=1, max_length=100)


class Message(BaseModel):
    role: str
    text: str


class History(BaseModel):
    messages: list[Message]
    approval: ApprovalPreview | None
    summary: str
