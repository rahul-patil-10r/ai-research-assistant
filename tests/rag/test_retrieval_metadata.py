from app.application.services.rag.vector_retrival_service import DefaultRetrievalService
from app.infrastruture.rag.embeddings.sentence_embedding_transformer import SentenceTransformerEmbedding
from app.infrastruture.rag.vector_storage.chroma_vector_database import ChromaVectorStore

def test_retrieval_preserves_source_metadata():
    embedder = SentenceTransformerEmbedding()
    vector_store = ChromaVectorStore()


    retrieval_service = DefaultRetrievalService(
        embedder=embedder,
        vector_store=vector_store
    )


    query = "How do citations work in a RAG system?"
    chunks = retrieval_service.retrieve(query, top_k=3)


    assert len(chunks) > 0


    for chunk in chunks:
        print("\nChunk:", chunk.content)
        print("Title:", chunk.metadata.get("title"))
        print("URL:", chunk.metadata.get("url"))

        

        assert chunk.metadata.get("title")
        assert chunk.metadata.get("url")


        