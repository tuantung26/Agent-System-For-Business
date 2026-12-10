from pydantic import BaseModel


class Stage(BaseModel):
    node: str
