from app.domain.entities.services.interfaces.research_tool import ResearchTool
from app.application.services.rag.vector_retrival_service import DefaultRetrievalService
from app.infrastruture.rag.embeddings.sentence_embedding_transformer import (
    SentenceTransformerEmbedding,
)
from app.infrastruture.rag.vector_storage.chroma_vector_database import (
    ChromaVectorStore,
)


class RetrieverTool(ResearchTool):
    """Tool wrapper around DefaultRetrievalService returning retrieved chunks."""

    def __init__(self, retriever: DefaultRetrievalService | None = None):
        self.retriever = retriever or DefaultRetrievalService(
            embedder=SentenceTransformerEmbedding(),
            vector_store=ChromaVectorStore(),
        )

    def execute(self, query: str, top_k: int = 5) -> dict:
        """Retrieve top-k matching document chunks for the given query."""
        chunks = self.retriever.retrieve(query, top_k=top_k)
        return {"results": [chunk.model_dump() for chunk in chunks]}
