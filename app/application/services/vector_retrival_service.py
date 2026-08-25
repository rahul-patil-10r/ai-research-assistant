from abc import ABC, abstractmethod
from app.domain.entities.chunk import Chunk
from app.infrastruture.rag.embeddings.embeddings_service import EmbeddingService
from app.infrastruture.rag.vector_storage.vector_store import VectorStore


class RetrievalService(ABC):

    @abstractmethod
    def retrieve(self, query: str, top_k: int) -> list[Chunk]:
        pass


class DefaultRetrievalService(RetrievalService):

    def __init__(
        self,
        embedder: EmbeddingService,
        vector_store: VectorStore
    ):
        self.embedder = embedder
        self.vector_store = vector_store

    def retrieve(self, query: str, top_k: int) -> list[Chunk]:

        query_embedding = self.embedder.generate_embedding(query)

        chunks = self.vector_store.search(
            query_embedding,
            top_k
        )

        return chunks