from app.application.services.rag.vector_retrival_service import DefaultRetrievalService
from app.domain.entities.chunk import Chunk


class FakeEmbedder:

    def generate_embedding(self, query):
        return [0.1, 0.2, 0.3]


class FakeVectorStore:

    def search(self, query_embedding, top_k):
        return [
            Chunk(
                id="chunk_0",
                document_id="doc_1",
                content="RAG retrieves relevant information",
                metadata={}
            ),
            Chunk(
                id="chunk_1",
                document_id="doc_1",
                content="Embeddings represent text as vectors",
                metadata={}
            )
        ]


def test_retrieval_service():

    embedder = FakeEmbedder()
    vector_store = FakeVectorStore()

    service = DefaultRetrievalService(
        embedder,
        vector_store
    )

    results = service.retrieve(
        query="What is RAG?",
        top_k=2
    )

    assert len(results) == 2

    assert isinstance(results[0], Chunk)
    assert isinstance(results[1], Chunk)

    assert results[0].id == "chunk_0"
    assert results[1].id == "chunk_1"