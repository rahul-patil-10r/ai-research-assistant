from abc import ABC, abstractmethod
from app.domain.entities.document import Document
from app.infrastruture.rag.chuncking.chunker_service import Chunker_server
from app.infrastruture.rag.embeddings.embeddings_service import EmbeddingService
from app.infrastruture.rag.vector_storage.vector_store import VectorStore


class IndexingService(ABC):
    @abstractmethod
    def index(self, document: Document) -> None:
        pass


class DefaultIndexingService(IndexingService):
    def __init__(
        self,
        chunker: Chunker_server,
        embedder: EmbeddingService,
        vectorservice: VectorStore,
    ):
        self.chunker = chunker
        self.embedder = embedder
        self.vectorservice = vectorservice

    def index(self, document: Document):
        chunks = self.chunker.chunk_doc(document)

        text = [chunk.content for chunk in chunks]

        embeddings = self.embedder.generate_embeddings(text)

        self.vectorservice.add(chunks, embeddings)
