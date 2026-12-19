
from app.application.services.rag.context_builder import ContextBuilder
from app.application.services.generation.prompt_builder import PromptBuilder
from app.application.services.rag.vector_retrival_service import DefaultRetrievalService
from app.infrastruture.rag.embeddings.sentence_embedding_transformer import SentenceTransformerEmbedding
from app.infrastruture.rag.vector_storage.chroma_vector_database import ChromaVectorStore
from app.application.services.generation.answer_generator import AnswerGenerator
from app.infrastruture.llm.llm_service import GeminiLLMService


def test_research_answer_generation():
    query = "What is RAG in a vector database?"

    embedding_service = SentenceTransformerEmbedding()
    vector_store = ChromaVectorStore()

    retrieval_service = DefaultRetrievalService(
        embedding_service,
        vector_store
    )

    context_builder = ContextBuilder(retrieval_service)
    context = context_builder.build_context(query, top_k=2)

    prompt_builder = PromptBuilder()
    prompt = prompt_builder.build_prompt(context, query)

    answer_generator = AnswerGenerator(GeminiLLMService())
    answer = answer_generator.generate(prompt)

    print("answer:", answer)

    assert isinstance(context, str)
    assert isinstance(prompt, str)
    assert query in prompt
    assert "Context:" in prompt
    assert "Question:" in prompt
    assert isinstance(answer, str)
    assert answer.strip() != ""
