# Vector database usage

This project includes `vectordb-doc-ingester`, a local MCP server that turns project documentation and source files into a searchable vector knowledge base. It is used to give AI assistants grounded, source-linked context from the workspace instead of relying only on the model's general training data.

## What it does

The vector database workflow has two modes:

1. **Ingestion** scans a directory, chunks supported files, creates embeddings through an OpenAI-compatible API, and stores the resulting vectors in local ChromaDB.
2. **Querying** starts an MCP server that exposes `query_knowledge_base`, allowing an MCP-capable assistant to retrieve the most relevant source passages for a question.

The implementation lives in `vectordb-doc-ingester/mcp_vector_server.py`. Configuration is read from `vectordb-doc-ingester/config.yaml` by default, or from the path in `VECTOR_DB_CONFIG`.

## How this project uses it

The workshop defines an `ingest` action in `workshop.yaml`:

```yaml
actions:
  ingest: |
    uv sync --project /project/workshop-framework/vectordb-doc-ingester
    uv run --project /project/workshop-framework/vectordb-doc-ingester /project/workshop-framework/vectordb-doc-ingester/mcp_vector_server.py --ingest /project/"$@"
```

This action prepares the ingester's Python environment with `uv`, then indexes a target path under `/project`. For example, ingesting a repository or documentation tree adds its Markdown, reStructuredText, JSON, YAML, and supported code files to the local ChromaDB store.

Once content is ingested, the MCP server can be started from `vectordb-doc-ingester` and connected to an MCP client such as VS Code Copilot, Claude Desktop, or OpenCode. The client can then call:

```text
query_knowledge_base(query, num_results=3, min_importance=None)
```

The tool returns matching chunks with metadata such as source file path, language, optional importance score, and optional rerank score.

## Ingestion flow

The ingestion pipeline is incremental and source-aware:

1. The ingester recursively scans the requested directory for supported file extensions.
2. It computes a SHA-256 hash for each matching file.
3. It compares hashes with `.ingest-state.json` to detect new, changed, and deleted files.
4. Deleted files and stale chunks for changed files are removed from ChromaDB.
5. New or changed files are loaded and normalized:
   - Markdown and reStructuredText are loaded as text.
   - JSON and YAML are converted to readable block YAML before chunking.
   - Code files are loaded with language metadata.
6. Optional gatekeeper assessment can skip invalid or low-importance files before embedding.
7. Files are split into chunks, using language-aware separators for common code languages.
8. Chunks are embedded through the configured OpenAI-compatible endpoint and stored in ChromaDB collection `local_docs`.

The state file lets repeated ingestion runs stay fast because unchanged files are skipped. Use `--force` when a full rebuild is needed, such as after changing the embedding model.

## Query flow

When an assistant calls `query_knowledge_base`:

1. The server opens the local ChromaDB database configured by `db_dir`.
2. The user query is embedded with the same embedding model used during ingestion.
3. ChromaDB performs semantic similarity search against stored chunks.
4. If reranking is enabled, a reranker model reorders the initial candidate set for stronger relevance.
5. Results can be filtered by `min_importance` when gatekeeper metadata is available.
6. The server returns source-labelled excerpts for the assistant to use as grounding context.

## Configuration

Start from `vectordb-doc-ingester/config.yaml.example` and create `config.yaml` with values for:

| Setting | Purpose |
|---|---|
| `api_url` | OpenAI-compatible API endpoint, usually LiteLLM Proxy. |
| `api_key` | API key for the endpoint. |
| `db_dir` | Local ChromaDB persistence directory. |
| `embed_model` | Embedding model route exposed by the API endpoint. |
| `sources` | Optional reusable directories or git repositories to sync and ingest. |
| `reranking` | Optional second-stage relevance reranking configuration. |
| `gatekeeper` | Optional LLM-based file quality and importance assessment. |

`config.yaml` is intentionally not committed because it may contain local paths and API credentials.

## Advantages

- **Grounded AI answers:** Assistants can answer using actual repository files, runbooks, and documentation instead of generic memory.
- **Semantic search:** Queries do not need exact keyword matches; related concepts can still retrieve relevant passages.
- **Source traceability:** Returned chunks include source paths, making it easier to verify where an answer came from.
- **Local-first storage:** ChromaDB persists vectors locally, keeping retrieval fast and portable for the workshop environment.
- **Incremental updates:** File hashing avoids re-embedding unchanged files, reducing refresh time and embedding cost.
- **Code and documentation coverage:** The ingester supports common documentation formats, structured configuration files, and many programming languages.
- **Cleaner indexes with gatekeeper:** Optional file assessment can skip generated, trivial, or low-value files before they pollute retrieval results.
- **Better relevance with reranking:** Optional reranking improves result ordering when raw vector similarity is not precise enough.
- **MCP-native integration:** Any MCP-capable client can use the same knowledge base through the `query_knowledge_base` tool.

## Operational notes

- Re-ingest after meaningful documentation or source changes so the knowledge base stays current.
- Keep ingestion roots focused; avoid vendored dependencies, generated build output, or very large unrelated directories.
- Keep the embedding model stable for a given database. If the embedding model changes, rebuild the database.
- Use `--clean` to remove the existing ChromaDB directory when a clean rebuild is required.
