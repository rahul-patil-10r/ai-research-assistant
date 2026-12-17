from enum import Enum
from pydantic import BaseModel, Field


class MetadataKey(str, Enum):
    TITLE = "title"
    URL = "url"
    SOURCE_TYPE = "source_type"


class Document(BaseModel):
    id: str
    content: str
    metadata: dict[str, str] = Field(default_factory=dict)
