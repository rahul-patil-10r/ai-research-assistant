from app.application.orchestrators.research_generation_pipeline import (
    ResearchGenerationPipeline,
)


class FakeContextBuilder:
    def build_context(self, query, top_k):
        return "Fake research context"


class FakePromptBuilder:
    def build_prompt(self, context, query):
        return f"Context: {context}\nQuestion: {query}"


class FakeAnswerGenerator:
    def generate(self, prompt):
        return "This is a fake research answer."


def test_research_generation_pipeline():
    pipeline = ResearchGenerationPipeline(
        context_builder=FakeContextBuilder(),
        prompt_builder=FakePromptBuilder(),
        answer_generator=FakeAnswerGenerator(),
    )

    answer = pipeline.generate_research_answer(
        query="What is RAG?",
        top_k=3,
    )

    assert answer == "This is a fake research answer."
