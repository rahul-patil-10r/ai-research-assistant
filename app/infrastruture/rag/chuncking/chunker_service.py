from abc import ABC, abstractmethod

from app.domain.entities.document import Document
from app.domain.entities.chunk import Chunk


class Chunker_server(ABC):

    @abstractmethod
    def chunk_doc(self, document: Document) -> list[Chunk]:
        pass