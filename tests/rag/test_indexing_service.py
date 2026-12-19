from app.application.services.rag.indexing_service import DefaultIndexingService
from app.domain.entities.document import Document
from app.domain.entities.chunk import Chunk


class FakeChunker:

    def chunk_doc(self, document):
        return [
            Chunk(
                id="chunk_0",
                document_id=document.id,
                content="RAG retrieves information",
                metadata={}
            ),
            Chunk(
                id="chunk_1",
                document_id=document.id,
                content="Embeddings represent text",
                metadata={}
            )
        ]


class FakeEmbedder:

    def generate_embeddings(self, texts):
        return [
            [0.1, 0.2],
            [0.3, 0.4]
        ]


class FakeVectorStore:

    def __init__(self):
        self.chunks = None
        self.embeddings = None

    def add(self, chunks, embeddings):
        self.chunks = chunks
        self.embeddings = embeddings


def test_indexing_pipeline():

    chunker = FakeChunker()
    embedder = FakeEmbedder()
    vector_store = FakeVectorStore()

    service = DefaultIndexingService(
        chunker,
        embedder,
        vector_store
    )

    document = Document(
        id="doc_1",
        content="RAG retrieves information. Embeddings represent text.",
        metadata={}
    )

    service.index(document)

    assert len(vector_store.chunks) == 2
    assert len(vector_store.embeddings) == 2

    assert vector_store.chunks[0].content == "RAG retrieves information"
    assert vector_store.chunks[1].content == "Embeddings represent text"