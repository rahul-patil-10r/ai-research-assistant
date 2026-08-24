from app.infrastruture.rag.vector_storage.vector_store import VectorStore
from app.domain.entities.chunk import Chunk
import chromadb


class ChromaVectorStore(VectorStore):

    def __init__(self):
        self.client = chromadb.PersistentClient(
            path="./chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="research_document"
        )

    def add(self, chunks: list[Chunk], embeddings: list[list[float]]):

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Number of chunks and embeddings must match"
            )

        self.collection.add(
            ids=[chunk.id for chunk in chunks],
            documents=[chunk.content for chunk in chunks],
            metadatas=[{
                **chunk.metadata,
                "document_id": chunk.document_id
            }
                for chunk in chunks],
            embeddings=embeddings
        )

    def search(
        self,
        query_embedding: list[float],
        top_k: int
    ) -> list[Chunk]:

        result = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        chunks = [
            Chunk(
                id=result["ids"][0][i],
                document_id=result["metadatas"][0][i]["document_id"],
                content=result["documents"][0][i],
                metadata=result["metadatas"][0][i]
            )
            for i in range(len(result["ids"][0]))
        ]

        return chunks

    def delete(self, ids: list[str]):
        self.collection.delete(ids=ids)