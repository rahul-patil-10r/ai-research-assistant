from abc import ABC, abstractmethod
from app.domain.entities.chunk import Chunk


class VectorStore(ABC):

    @abstractmethod
    def add( self,chunks: list[Chunk],embeddings: list[list[float]]):
        pass

    @abstractmethod
    def search(
        self,query_embedding: list[float],top_k: int) -> list[Chunk]:
        pass

    @abstractmethod
    def delete(self, ids: list[str]):
        pass