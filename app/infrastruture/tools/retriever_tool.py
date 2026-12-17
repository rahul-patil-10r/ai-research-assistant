from app.domain.entities.services.interfaces.research_tool import ResearchTool
from app.application.services.vector_retrival_service import DefaultRetrievalService
from app.infrastruture.rag.embeddings.sentence_embedding_transformer import (
    SentenceTransformerEmbedding,
)
from app.infrastruture.rag.vector_storage.chroma_vector_database import (
    ChromaVectorStore,
)


class RetrieverTool(ResearchTool):

    def __init__(self):
        self.retriever = DefaultRetrievalService(
            embedding_service=SentenceTransformerEmbedding(),
            vector_store=ChromaVectorStore(),
        )

    def execute(self, query: str) -> dict:
        return self.retriever.retrieve(query)
