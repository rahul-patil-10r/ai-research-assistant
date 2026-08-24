from app.infrastruture.rag.embeddings.embeddings_service import EmbeddingService
from sentence_transformers import SentenceTransformer

class SentenceTransformerEmbedding(EmbeddingService):
    def __init__(self):
        self.embedding_model=SentenceTransformer("all-MiniLM-L6-v2")
        
        
    def generate_embedding(self, text)->list[list[float]]:
        return self.embedding_model.encode(text).tolist()

    def generate_embeddings(self,texts)->list[list[float]]:
        return self.embedding_model.encode(texts).tolist()
    