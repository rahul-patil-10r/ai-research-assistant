# AI Research Assistant

An AI Research Assistant built in Python following Clean Architecture principles. The project currently implements a RAG (Retrieval-Augmented Generation) pipeline backed by ChromaDB and Sentence Transformers, multiple LLM provider integrations, and the core building blocks for agentic query analysis, research planning, and tool selection.

---

## Architecture Overview

```text
ai-research-assistant/
├── app/
│   ├── domain/                  # Core entities & tool interface
│   ├── application/             # Use cases, orchestrators & service logic
│   ├── infrastruture/           # DI container, LLMs, RAG storage, search & tools
│   ├── serving/                 # API / frontend layer (placeholder)
│   ├── shared/                  # Shared utilities (placeholder)
│   └── main.py                  # RAG pipeline entrypoint
├── scripts/                     # Utility scripts (sample indexing, arXiv check)
├── tests/                       # Unit & integration tests
├── main.py                      # Root banner script
└── requirements.txt
```

---

## What Has Been Built So Far

### 1. Domain Layer (`app/domain/entities/`)
- **Documents & Chunks**: `Document`, `MetadataKey` (`document.py`), and `Chunk` (`chunk.py`) for preserving source metadata (`title`, `url`, `source_type`) across chunking and retrieval.
- **Research Models**: `ResearchQuery`, `Depth` (`basic`, `standard`, `deep`), `ResearchType` (`technical`, `general`, `comparative`), `ResearchResult`, `Source`, `SourceType` (`web`, `paper`, `pdf`, `book`), and `Message` / `MessageRole`.
- **Agentic Planning Models & Interfaces**:
  - `QueryAnalyzer` (`query_analyzer.py`) — structured analysis with `research_type`, `complexity`, `subtopics`, and `research_requirements`.
  - `ResearchPlan` (`ResearchPlanning.py`) — ordered `execution_steps`.
  - `ToolCall` & `ToolSelection` (`tool_selection.py`) — mapped tool calls (`tool_name`, `query`).
  - `ResearchTool` (`services/interfaces/research_tool.py`) — abstract tool contract.

### 2. Application Layer (`app/application/`)
- **RAG Generation Pipeline** (`orchestrators/research_generation_pipeline.py`):
  - `ResearchGenerationPipeline` orchestrates `ContextBuilder` -> `PromptBuilder` -> `AnswerGenerator`.
  - `DefaultRetrievalService` (`services/rag/vector_retrival_service.py`) embeds queries and retrieves top-`k` chunks from the vector store.
  - `DefaultIndexingService` (`services/rag/indexing_service.py`) chunks documents, generates embeddings, and persists them to the vector store.
  - `ContextBuilder` (`services/rag/context_builder.py`) formats retrieved chunks and source metadata into prompt context.
- **Agentic Planning & Tooling Services**:
  - `QueryAnalyzerService` (`services/planning/query_analyzer_service.py`) — analyzes a query into a structured `QueryAnalyzer` model.
  - `ResearchPlanner` (`services/planning/research_planner.py`) — produces a step-by-step `ResearchPlan` from query analysis.
  - `ToolSelectionService` (`services/tools/tool_selection_service.py`) — maps plan steps to `web_search`, `paper_search`, or `retriever` tool calls.
  - `ToolRegistry` (`services/tools/tool_registry.py`) & `ToolExecutionService` (`services/tools/tool_execution_services.py`) — register and execute `ResearchTool` instances from a `ToolSelection`.
- **Generation & LLM Abstraction**:
  - `PromptBuilder` (`services/generation/prompt_builder.py`) — builds prompts for grounded RAG answers, query analysis, research planning, and tool selection.
  - `AnswerGenerator` (`services/generation/answer_generator.py`) — generates answers via an `LLMService`.
  - `LLMService` (`services/generation/llm_service.py`) — abstract interface for LLM providers.
- **Research Services**:
  - `ProcessResearchQuery`, `DefaultResearchOrchestrator`, `DefaultResearchService` (`services/research/research_service.py`), and `SourceRetriever` / `FakeSourceRetriever` (`services/research/source_retriever.py`).

### 3. Infrastructure Layer (`app/infrastruture/`)
- **Dependency Injection**: `DependencyInjectionContainer` (`dependency_injection.py`) wires the embedding model, ChromaDB store, retrieval service, context/prompt builders, `GeminiLLMService`, and `ResearchGenerationPipeline`.
- **LLM Integrations** (`llm/llm_service.py`):
  - `GeminiLLMService` (Google GenAI SDK, default `gemini-3.5-flash-lite`)
  - `OllamaLLMService` (local Ollama, default `llama3:latest`)
  - `OnlineLlmService` (Hugging Face Router, default `deepseek-ai/DeepSeek-V4-Pro`)
- **RAG Pipeline Components** (`rag/`):
  - `Chunker` (`rag/chuncking/chunker.py`) using `RecursiveCharacterTextSplitter`
  - `SentenceTransformerEmbedding` (`rag/embeddings/sentence_embedding_transformer.py`) using `all-MiniLM-L6-v2`
  - `ChromaVectorStore` (`rag/vector_storage/chroma_vector_database.py`) using persistent `./chroma_db` (`research_document` collection)
- **External Retrieval & Tools**:
  - `PaperSearchService` & `PaperSearchTool` — searches arXiv papers via `feedparser`.
  - `TavilySourceRetriever` & `WebSearchTool` — web search via Tavily.
  - `RetrieverTool` — vector store retrieval tool wrapper.

---

## Setup & Usage

### 1. Create a virtual environment and install dependencies
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> **Note:** Additional packages imported by some modules (`google-genai`, `tavily-python`, `feedparser`, `ollama`, `langchain-text-splitters`) may need to be installed separately until added to `requirements.txt`.

### 2. Configure environment variables
Create a `.env` file in the project root with the keys for the providers you use:
```env
gemini_api_key=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
HFKey=your_huggingface_token
```

### 3. Index sample documents into ChromaDB
```bash
python -m scripts.index_sample_documents
```

### 4. Run the RAG pipeline
```bash
python -m app.main
```

### 5. Run unit tests
Offline unit tests using fakes/mocks:
```bash
python -m pytest tests/rag/chunk_test.py tests/rag/test_indexing_service.py tests/rag/test_retrieval_service.py tests/research/test_research_generation_pipeline.py tests/tools/test_tool_registry.py tests/tools/test_tool_execution_service.py
```

---

## Current Status & Known Gaps

- **Agentic Execution Loop:** `QueryAnalyzerService`, `ResearchPlanner`, `ToolSelectionService`, `ToolRegistry`, and `ToolExecutionService` are implemented, but not yet wired into an end-to-end orchestrator.
- **Legacy Research Service:** `DefaultResearchService` calls `AnswerGenerator.generate(query, sources)` with two arguments instead of one prompt string.
- **Serving Layer:** `app/serving/api/frontend` and `scripts/run_research_assistant.py` are not yet implemented.
- **Test Isolation:** Several tests in `tests/` call live external APIs or use the shared `./chroma_db` directory instead of mocks/temporary paths.
