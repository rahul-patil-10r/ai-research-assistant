from app.application.services.rag.vector_retrival_service import RetrievalService


class ContextBuilder:
    def __init__(self, retrival_service: RetrievalService):
        self.vector_retrival = retrival_service

    def build_context(self, query: str, top_k: int) -> str:
        chunks = self.vector_retrival.retrieve(query, top_k)

        if not chunks:
            return "No relevant context found."

        context = "\n\n".join(
            f"Title: {chunk.metadata.get('title', 'unknown_title')}\n"
            f"Content: {chunk.content}"
            for chunk in chunks
        )

        sources = "\n\n".join(
            f"URL: {chunk.metadata.get('url', 'no_url')}\n"
            f"Source Type: {chunk.metadata.get('source_type', 'unknown_source')}"
            for chunk in chunks
        )

        return f"{context}\n\nSources:\n{sources}"
