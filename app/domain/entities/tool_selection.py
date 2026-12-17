from pydantic import BaseModel


class ToolCall(BaseModel):
    tool_name: str
    query: str


class ToolSelection(BaseModel):
    tool_calls: list[ToolCall]
