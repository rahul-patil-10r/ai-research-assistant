from abc import ABC, abstractmethod

class EmbeddingService(ABC):
    @abstractmethod
    def generate_embedding(self,text:str)->list[float]:
        pass

    @abstractmethod
    def generate_embeddings(self,texts: list[str])->list[list[float]]:
        pass