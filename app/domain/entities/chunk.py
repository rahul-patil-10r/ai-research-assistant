from pydantic import BaseModel, Field

from app.domain.entities.document import MetadataKey


class Chunk(BaseModel):
    id: str
    document_id: str
    content: str
    metadata: dict[str, str] = Field(default_factory=dict)