
from app.domain.entities.document import Document
from app.infrastruture.rag.chuncking.chunker import Chunker
from app.infrastruture.rag.embeddings.sentence_embedding_transformer import SentenceTransformerEmbedding
from app.infrastruture.rag.vector_storage.chroma_vector_database import ChromaVectorStore
from app.application.services.rag.indexing_service import DefaultIndexingService


def main():
    # Initialize the existing Phase 3 components
    chunker = Chunker(chunk_size=500, chunk_overlap=50)
    embedder = SentenceTransformerEmbedding()
    vector_store = ChromaVectorStore()

    indexing_service = DefaultIndexingService(
        chunker=chunker,
        embedder=embedder,
        vectorservice=vector_store
    )

    # Sample research documents
    documents = [
        Document(
            id="rag_intro_001",
            content=(
                "Retrieval-Augmented Generation (RAG) combines information "
                "retrieval with large language models. First, a retriever "
                "finds relevant document chunks. These chunks are added to "
                "the prompt as context, helping the language model generate "
                "an answer grounded in the retrieved information."
            ),
            metadata={
                "title": "Introduction to RAG",
                "url": "https://example.com/rag-introduction",
                "source_type": "sample"
            }
        ),
        Document(
            id="vector_db_001",
            content=(
                "A vector database stores vector embeddings and associated "
                "metadata. Embeddings represent text as numerical vectors. "
                "A similarity search compares a query embedding with stored "
                "embeddings to retrieve relevant documents. ChromaDB supports "
                "storing documents, embeddings, IDs, and metadata."
            ),
            metadata={
                "title": "Understanding Vector Databases",
                "url": "https://example.com/vector-databases",
                "source_type": "sample"
            }
        ),
        Document(
            id="rag_citations_001",
            content=(
                "Citations connect statements in a research answer to their "
                "supporting sources. Source metadata such as title and URL "
                "should be preserved during document chunking and retrieval. "
                "This allows an application to present source references "
                "alongside a generated answer."
            ),
            metadata={
                "title": "Citations in RAG Systems",
                "url": "https://example.com/rag-citations",
                "source_type": "sample"
            }
        )
    ]

    for document in documents:
        indexing_service.index(document)
        print(f"Indexed: {document.metadata['title']}")

    print("Sample document indexing completed.")


if __name__ == "__main__":
    main()

