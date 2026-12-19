from app.application.services.generation.prompt_builder import PromptBuilder
from app.application.services.rag.context_builder import ContextBuilder
from app.application.services.generation.answer_generator import AnswerGenerator


class ResearchGenerationPipeline:
    def __init__(
        self,
        context_builder: ContextBuilder,
        prompt_builder: PromptBuilder,
        answer_generator: AnswerGenerator,
    ):
        self.context_builder = context_builder
        self.prompt_builder = prompt_builder
        self.answer_generator = answer_generator

    def generate_research_answer(self, query: str, top_k: int) -> str:
        context = self.context_builder.build_context(query, top_k)
        prompt = self.prompt_builder.build_prompt(context, query)
        answer = self.answer_generator.generate(prompt)

        return answer
