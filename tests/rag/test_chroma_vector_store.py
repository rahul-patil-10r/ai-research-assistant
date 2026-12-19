from app.infrastruture.rag.vector_storage.chroma_vector_database import ChromaVectorStore
from app.infrastruture.rag.embeddings.sentence_embedding_transformer import SentenceTransformerEmbedding
from app.domain.entities.chunk import Chunk


def create_test_data():
    docs = [
        "RAG retrieves information",
        "Embeddings represent text as vectors",
        "ChromaDB stores vectors"
    ]

    chunks = [
        Chunk(
            id=f"test_chunk_{i}",
            document_id="test_doc_1",
            content=text,
            metadata={
                "title": "Test Document",
                "url": "https://example.com",
                "source_type": "test",
                "document_id": "test_doc_1"
            }
        )
        for i, text in enumerate(docs)
    ]

    embedding_service = SentenceTransformerEmbedding()

    texts = [chunk.content for chunk in chunks]

    embeddings = embedding_service.generate_embeddings(texts)

    return chunks, embeddings


def test_add():
    vector_store = ChromaVectorStore()

    chunks, embeddings = create_test_data()

    vector_store.add(chunks, embeddings)

    result = vector_store.collection.get(
        ids=[chunk.id for chunk in chunks]
    )

    assert len(result["ids"]) == 3
    assert result["ids"] == [
        "test_chunk_0",
        "test_chunk_1",
        "test_chunk_2"
    ]

    assert result["documents"] == [
        "RAG retrieves information",
        "Embeddings represent text as vectors",
        "ChromaDB stores vectors"
    ]


def test_search():
    vector_store = ChromaVectorStore()

    chunks, embeddings = create_test_data()

    vector_store.add(chunks, embeddings)

    query_embedding = embeddings[0]

    results = vector_store.search(
        query_embedding=query_embedding,
        top_k=2
    )

    assert len(results) == 2

    assert all(
        isinstance(chunk, Chunk)
        for chunk in results
    )


def test_delete():
    vector_store = ChromaVectorStore()

    chunks, embeddings = create_test_data()

    vector_store.add(chunks, embeddings)

    ids = [chunk.id for chunk in chunks]

    vector_store.delete(ids)

    result = vector_store.collection.get(
        ids=ids
    )

    assert len(result["ids"]) == 0