# AI Research Assistant — Agent Guide

> This file is automatically loaded by Antigravity for this repository and all its subdirectories. Keep it accurate whenever architecture, dependencies, commands, or rules change.

---

## 1. Platform Description

**AI Research Assistant** is a Python application designed around **Clean Architecture** that combines Retrieval-Augmented Generation (RAG), external search tools, and agentic research planning to answer research questions with grounded context and source references.

- **Owner goal:** Built step by step as a learning project for designing and scaling production-style AI systems. Favor clear explanations, clean contracts, and incremental changes over opaque over-engineering.
- **What is implemented today:**
  - **Document Indexing Pipeline:** Chunks documents, generates Sentence Transformer embeddings, and stores them in persistent ChromaDB (`./chroma_db`, collection `research_document`).
  - **RAG Answer Pipeline:** `ResearchGenerationPipeline` coordinates `ContextBuilder` -> `PromptBuilder` -> `AnswerGenerator` using `DependencyInjectionContainer` (wired in `app/main.py`).
  - **Agentic Planning & Tooling Building Blocks:** `QueryAnalyzerService`, `ResearchPlanner`, `ToolSelectionService`, `ToolRegistry`, and `ToolExecutionService`, plus `PaperSearchTool` (arXiv), `WebSearchTool` (Tavily), and `RetrieverTool` (ChromaDB).
  - **LLM Providers:** `GeminiLLMService`, `OllamaLLMService`, and `OnlineLlmService` (Hugging Face router).
- **Not yet completed:**
  - End-to-end orchestrator wiring `QueryAnalyzerService` -> `ResearchPlanner` -> `ToolSelectionService` -> `ToolExecutionService` -> final synthesis.
  - FastAPI serving layer / frontend (`app/serving/api/frontend/`) and `scripts/run_research_assistant.py`.
  - Legacy `DefaultResearchService.research()` still calls `AnswerGenerator.generate(query, sources)` with 2 arguments instead of a single `prompt: str`.

---

## 2. Code Structure

```text
ai-research-assistant/
├── AGENTS.md                        # Always-on agent instructions (this file)
├── README.md                        # User-facing documentation & setup guide
├── main.py                          # Root initialization banner script
├── requirements.txt                 # Python dependencies (keep in sync with ara/)
├── .gitignore                       # Ignores ara/, .env, chroma_db/, *.log, .DS_Store, caches
├── .gitattributes                   # Git LFS patterns (*.pt, *.pth, *.bin, *.h5)
├── ara/                             # Local Python 3.14 virtual environment (NEVER commit)
├── app/
│   ├── main.py                      # RAG pipeline entrypoint
│   ├── domain/                      # Pure entities & interfaces (no infra deps)
│   │   └── entities/
│   │       ├── chunk.py             # Chunk
│   │       ├── document.py          # Document, MetadataKey
│   │       ├── message.py           # Message, MessageRole
│   │       ├── query_analyzer.py    # QueryAnalyzer
│   │       ├── research_query.py    # ResearchQuery, Depth, ResearchType
│   │       ├── research_result.py   # ResearchResult
│   │       ├── ResearchPlanning.py  # ResearchPlan (legacy PascalCase filename)
│   │       ├── source.py            # Source, SourceType
│   │       ├── tool_selection.py    # ToolCall, ToolSelection
│   │       └── services/interfaces/
│   │           └── research_tool.py # ResearchTool ABC
│   ├── application/                 # Business logic, orchestration & services
│   │   ├── dto/                     # Empty placeholder
│   │   ├── use_cases/
│   │   │   └── process_research_query.py
│   │   ├── orchestrators/
│   │   │   ├── research_generation_pipeline.py
│   │   │   └── research_orchestrator.py
│   │   └── services/                # Grouped by domain responsibility
│   │       ├── generation/          # answer_generator.py, llm_service.py, prompt_builder.py
│   │       ├── rag/                 # context_builder.py, indexing_service.py, vector_retrival_service.py
│   │       ├── planning/            # query_analyzer_service.py, research_planner.py
│   │       ├── tools/               # tool_registry.py, tool_selection_service.py, tool_execution_services.py
│   │       └── research/            # research_service.py, source_retriever.py
│   ├── infrastruture/               # NOTE: intentional existing spelling without 'c'
│   │   ├── dependency_injection.py  # DependencyInjectionContainer
│   │   ├── llm/llm_service.py       # Gemini, Ollama & HF router implementations
│   │   ├── rag/
│   │   │   ├── chuncking/           # Chunker_server ABC, Chunker (RecursiveCharacterTextSplitter)
│   │   │   ├── embeddings/          # EmbeddingService ABC, SentenceTransformerEmbedding
│   │   │   └── vector_storage/      # VectorStore ABC, ChromaVectorStore
│   │   ├── retrieval/
│   │   │   └── tavily_retrival_service.py  # TavilySourceRetriever
│   │   ├── services/
│   │   │   └── paper_search_service.py     # arXiv API search via feedparser
│   │   └── tools/                   # paper_search_tool.py, retriever_tool.py, web_search_tool.py
│   ├── serving/api/frontend/        # Empty placeholder
│   └── shared/
│       └── json_utils.py            # extract_json (strips optional Markdown code fences)
├── scripts/
│   ├── index_sample_documents.py    # Seeds 3 sample RAG docs into ./chroma_db
│   ├── paper_search_script.py       # Standalone arXiv query script
│   └── run_research_assistant.py    # Empty placeholder
└── tests/
    ├── dummy_test.py
    ├── rag/                         # chunk_test.py, embedding_testing.py, test_chroma_vector_store.py,
    │                                # test_indexing_service.py, test_retrieval_service.py, test_retrieval_metadata.py
    ├── generation/                  # test_llm_service.py, test_prompt_builder.py
    ├── planning/                    # query_analyzed_test.py, research_planner.py
    ├── tools/                       # test_tools.py, test_tool_registry.py, test_tool_execution_service.py
    └── research/                    # test_process_research_query.py, test_research_generation_pipeline.py
```

---

## 3. Code Style & Architecture

### Architecture Rules (Clean Architecture)
- **Dependency direction:** `serving` -> `application` -> `domain`; `infrastruture` implements interfaces used by `application`/`domain`.
- **Keep layers separated:**
  - `domain/` contains Pydantic entities, enums, and abstract interfaces — no HTTP, DB, or SDK imports.
  - `application/` orchestrates workflows using abstract interfaces (prefer `LLMService` over concrete `GeminiLLMService` in new/updated code).
  - `infrastruture/` holds external SDKs, vector DBs, embedding models, HTTP clients, and `DependencyInjectionContainer`.
- **Service placement:** New services must go into the matching subpackage under `app/application/services/` (`generation/`, `rag/`, `planning/`, `tools/`, `research/`, or a new cohesive subfolder with `__init__.py`), and new tests into the matching subfolder under `tests/`.
- **Constructor Dependency Injection:** Pass collaborators into `__init__` (with optional `| None = None` defaults for tool wrappers like `WebSearchTool` and `RetrieverTool`) so classes are easy to test with fakes/mocks.

### Python Conventions & Type Hints
- **Type hints everywhere:** Use explicit parameter and return annotations on all functions and methods.
- **Modern Python typing:** Prefer built-in generics (`list[str]`, `dict[str, Any]`) and union syntax (`X | None`), not legacy `List`, `Dict`, `Optional`.
- **`__init__` return type:** Omit or use `-> None` (never `-> str` or other types).
- **Data models:** Use **Pydantic v2** `BaseModel` for entities and structured LLM outputs (`model_dump()`, `model_dump_json()`, `model_validate_json()`). Use `(str, Enum)` for string enums — **never add trailing commas** on enum members (they turn values into tuples).
- **Abstractions:** Use `abc.ABC` and `@abstractmethod` for ports/interfaces.
- **Naming conventions:**
  - Files/modules/functions: `snake_case` (new test files must use `test_*.py` so pytest discovers them automatically).
  - Classes: `PascalCase`.
  - Constants/enum members: `UPPER_SNAKE_CASE`.
  - **Existing typo paths to preserve unless explicitly renaming repo-wide:** `app/infrastruture/`, `chuncking/`, `vector_retrival_service.py`, `tavily_retrival_service.py`, `ResearchPlanning.py`, `Chunker_server`.
- **Docstrings & clarity:** Add concise docstrings for new public classes/methods. Keep functions small and single-purpose. Avoid top-level side effects (guard scripts with `if __name__ == "__main__":`).

---

## 4. Libraries Used

### Listed in `requirements.txt`
- **Backend / API / HTTP:** `fastapi`, `uvicorn[standard]`, `pydantic`, `jinja2`, `httpx`, `requests`, `python-dotenv`
- **Testing:** `pytest`
- **AI / ML:** `numpy`, `scipy`, `torch`, `scikit-learn`, `pandas`
- **NLP / Embeddings:** `transformers`, `sentence-transformers`, `tiktoken`
- **LLM & RAG:** `langchain`, `langchain-core`, `langchain-classic`, `langchain-text-splitters`, `chromadb`, `google-genai`, `ollama`
- **Search & Parsing:** `feedparser` (arXiv feeds), `tavily-python` (Tavily web search)
- **Visualization:** `matplotlib`

### Environment Variables (`.env`)
- `gemini_api_key` — used by `GeminiLLMService` (note lowercase name)
- `TAVILY_API_KEY` — used by `TavilySourceRetriever`
- `HFKey` — used by `OnlineLlmService`

---

## 5. Standard Commands

Always use the project virtual environment (`ara/`) and run Python modules with `-m` so imports from `app/` resolve properly.

### Environment & Dependencies
```bash
# Check installed packages
ara/bin/pip list

# Install a new package (AND add it to requirements.txt!)
ara/bin/pip install <package-name>
```

### Running the Project & Scripts
```bash
# Index 3 sample RAG documents into ./chroma_db
ara/bin/python -m scripts.index_sample_documents

# Run the RAG pipeline entrypoint
ara/bin/python -m app.main

# Run standalone arXiv search script
ara/bin/python -m scripts.paper_search_script
```

### Testing
```bash
# Run all offline unit tests (no network or live DB needed)
ara/bin/python -m pytest tests/dummy_test.py tests/rag/chunk_test.py tests/rag/test_indexing_service.py tests/rag/test_retrieval_service.py tests/research/test_research_generation_pipeline.py tests/tools/test_tool_registry.py tests/tools/test_tool_execution_service.py -v

# Run tool integration tests (requires network + TAVILY_API_KEY; retriever uses ./chroma_db)
ara/bin/python -m pytest tests/tools/test_tools.py -s
```

### Git Workflow
```bash
# Inspect status and diffs before committing
git status
git diff

# Stage, commit, and push to main
git add <files>
git commit -m "<clear descriptive message>"
git push origin main
```

---

## 6. Critical Rules

1. **Never commit sensitive, generated, or virtual-env files:**
   - Do **not** track or commit `ara/`, `.venv/`, `.env`, `chroma_db/`, `.DS_Store`, `*.log`, or `__pycache__/`.
   - Always check `git status` before committing. GitHub rejects single files over 100 MB (e.g., `libtorch_cpu.dylib` in `ara/`).
2. **Protect secrets:** Never read, print, log, or paste API key values from `.env` (checking whether a key name exists is fine).
3. **Keep `requirements.txt` in sync:** Whenever a new Python package is installed into `ara/`, add it to `requirements.txt` in the same session.
4. **Always run pytest via `ara/bin/python -m pytest`:** Bare `pytest` fails to import `app` unless `PYTHONPATH=.` is set.
5. **Respect existing imports and scope:**
   - Do not rename existing typo paths (`app/infrastruture/`, etc.) unless the user explicitly asks for a repo-wide rename.
   - When moving or renaming any module, grep the entire repo (`app/`, `scripts/`, `tests/`, `README.md`) and update every reference, then verify imports and offline tests.
   - Do not make unrequested refactors or delete files the user did not ask to remove.
6. **Do not break tool contracts:** `ResearchTool.execute(self, query: str) -> dict` returns structured dicts; `WebSearchTool`, `RetrieverTool`, and `PaperSearchTool` all return `{"results": [...]}`.
7. **Prefer offline/mocked tests:** For new unit tests, mock external APIs (Gemini, Tavily, arXiv, Hugging Face) and use pytest `tmp_path` instead of writing to `./chroma_db`.
8. **Git safety:** Never force-push or rewrite commits that are already on `origin/main` unless explicitly requested.
9. **Keep documentation current:** Update `README.md` and `AGENTS.md` when folders, dependencies, or major flows change.
10. **Support learning:** When implementing or reviewing features, explain *why* design choices, bugs, or architectural boundaries matter — keep replies concise and direct.

---

## 7. Project Build History (How It Was Built Till Now)

Chronological milestone history based on `git log` on `main` and current workspace state:

| Phase / Date | Commit(s) | What Was Built / Changed |
| --- | --- | --- |
| **Phase 0 — Initial Setup** (2026-08-06) | `ca88f0a`, `6c4f1a0` | Initialized repository skeleton (`main.py`, `README.md`, `.gitignore`, `.env`, `requirements.txt`). |
| **Phase 1 — Domain Layer** (2026-08-14) | `4e64494` | Added core domain entities (`message.py`, `research_query.py`, `research_result.py`, `source.py`), initial `.gitignore`, and `README.md`. |
| **Phase 2 — Application Flow & Web Search** (2026-08-14 to 2026-08-19) | `e8cc324`, `06644f1`, `0856004`, `1407fb3`, `88d8e52` | Built `ProcessResearchQuery` use case, `DefaultResearchOrchestrator`, `DefaultResearchService`, `SourceRetriever`/`FakeSourceRetriever`, `TavilySourceRetriever` (Tavily web search), and `test_process_research_query.py`. |
| **Phase 3 — RAG Indexing & Retrieval** (2026-08-24 to 2026-08-25) | `823c798`, `a5a2af5` | Added `Document`/`MetadataKey`/`Chunk` entities, `Chunker` (`RecursiveCharacterTextSplitter`), `SentenceTransformerEmbedding` (`all-MiniLM-L6-v2`), `ChromaVectorStore` (`./chroma_db`), `DefaultIndexingService`, `DefaultRetrievalService`, updated LLM implementations, and added RAG tests (`chunk_test.py`, `embedding_testing.py`, `test_chroma_vector_store.py`, `test_indexing_service.py`, `test_retrieval_service.py`). |
| **Phase 4 / 5 — Generation Pipeline, DI & Agentic Planning** (2026-12-17) | `a139b26` | Added `ContextBuilder`, `PromptBuilder`, `ResearchGenerationPipeline`, `DependencyInjectionContainer`, `app/main.py`, `scripts/index_sample_documents.py`, `scripts/paper_search_script.py`, `QueryAnalyzer` + `QueryAnalyzerService`, `ResearchPlan` + `ResearchPlanner`, `ToolCall`/`ToolSelection` + `ToolSelectionService`, `ResearchTool` interface, `PaperSearchService`/`PaperSearchTool`, `WebSearchTool`, `RetrieverTool`, `.gitattributes`, and expanded tests. Also cleaned Git history by resetting unpushed commits that had accidentally tracked `ara/` (~34k files including `libtorch_cpu.dylib`) and `.env`, and removed tracked `.venv/` and `chroma_db/` from `main`. |
| **Docs Milestone** (2026-12-17) | `e7ae8a0` | Replaced stub `README.md` with full documentation covering architecture, implemented components, setup, env vars, commands, and known gaps. |
| **Phase 5.4 — Tool Fixes, Registry & Execution** (2026-12-18) | `2f923d5` | Installed `feedparser` (`6.0.14`) and `tavily-python` (`0.8.5`) into `ara/` and added them to `requirements.txt`. Fixed `WebSearchTool` (`TavilySourceRetriever` + `ResearchQuery` -> `{"results": [...]}`) and `RetrieverTool` (`embedder=` + `top_k=5` -> `{"results": [...]}`). Added `ToolRegistry`, `ToolExecutionService`, `test_tool_registry.py`, and `test_tool_execution_service.py`. Uncommented and verified all 3 tests in `test_tools.py` passed (`3 passed`). |
| **Local Reorganization** (2026-12-18, uncommitted) | — | Reorganized `app/application/services/` into 5 subpackages (`generation/`, `rag/`, `planning/`, `tools/`, `research/`), updated all imports across `app/`, `scripts/`, `tests/`, and `README.md`, reorganized `tests/` into matching subfolders (`rag/`, `generation/`, `planning/`, `tools/`, `research/` + root `dummy_test.py`), verified 14/14 offline unit tests pass, and created this `AGENTS.md`. |

### Key Lessons Captured During Development
- **Git hygiene:** Keep virtual envs (`ara/`, `.venv/`), `.env`, and `./chroma_db` ignored *before* committing — otherwise pushing fails or stalls on GitHub's 100 MB file limit (`libtorch_cpu.dylib`).
- **Contract consistency:** Keeping clear `ResearchTool.execute(query: str) -> dict` and `DefaultRetrievalService.__init__(embedder=...)` contracts prevents silent breakage between tools and tests.
- **Modular layout:** Grouping services and tests by domain responsibility (`rag/`, `generation/`, `planning/`, `tools/`, `research/`) makes the repository easier to navigate as the system grows.
