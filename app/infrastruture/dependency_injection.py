from app.infrastruture.rag.embeddings.sentence_embedding_transformer import (
    SentenceTransformerEmbedding,
)
from app.infrastruture.rag.vector_storage.chroma_vector_database import (
    ChromaVectorStore,
)

from app.application.services.rag.vector_retrival_service import DefaultRetrievalService

from app.application.services.rag.context_builder import ContextBuilder
from app.application.services.generation.prompt_builder import PromptBuilder
from app.application.services.generation.answer_generator import AnswerGenerator
from app.infrastruture.llm.llm_service import GeminiLLMService
from app.application.orchestrators.research_generation_pipeline import (
    ResearchGenerationPipeline,
)


class DependencyInjectionContainer:
    def __init__(self):
        self.embedding_transformer = SentenceTransformerEmbedding()
        self.vector_store = ChromaVectorStore()
        self.retrieval_service = DefaultRetrievalService(
            embedder=self.embedding_transformer,
            vector_store=self.vector_store,
        )
        self.context_builder = ContextBuilder(self.retrieval_service)
        self.prompt_builder = PromptBuilder()
        self.llm_service = GeminiLLMService()

        self.answer_generator = AnswerGenerator(self.llm_service)

        self.research_generation_pipeline = ResearchGenerationPipeline(
            context_builder=self.context_builder,
            prompt_builder=self.prompt_builder,
            answer_generator=self.answer_generator,
        )

    def get_research_pipeline(self) -> ResearchGenerationPipeline:
        return self.research_generation_pipeline
