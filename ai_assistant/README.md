# AI Assistant

FastAPI application that provides a SaaS support assistant backed by PostgreSQL with pgvector.

The project combines:

- RAG search across Markdown documents indexed as vector embeddings
- Standard, streaming, agent, and LangGraph workflow endpoints
- A demo subscription and payment data service
- Support ticket creation and persistent chat thread identifiers
- LangFuse callback tracing
- PostgreSQL migrations managed by Alembic

## Stack

- Python 3.12+
- FastAPI and Uvicorn
- LangChain and LangGraph
- Google Generative AI embeddings and chat models
- PostgreSQL 17 with pgvector
- SQLAlchemy 2 and Alembic
- Docker Compose

## Project structure

```text
app/
  api/          FastAPI routes
  ai/           Chat model, embeddings, prompts, agent, and workflow
  db/           SQLAlchemy models and database session
  repositories/ Database access for chunks and support tickets
  schemas/      Pydantic request and response models
  services/     RAG, chat, billing, and ticket services
data/docs/      Knowledge base Markdown documents
scripts/        Knowledge-base indexing script
alembic/        Database migrations
```

## Requirements

- Docker and Docker Compose
- Python 3.12 or newer
- A Google AI API key

## Configuration

Create `ai_assistant/.env`:

```dotenv
CHAT_MODEL_API_KEY=your-google-ai-api-key
CHAT_MODEL=gemini-3.6-flash
CHAT_MODEL_PROVIDER=google_genai
EMBEDDING_MODEL=gemini-embedding-001
EMBEDDING_DIMENSIONS=768
DATABASE_URL=postgresql+psycopg://course:course@127.0.0.1:55432/ai_course
MAX_DISTANCE=0.25
```

Only `CHAT_MODEL_API_KEY` and `DATABASE_URL` are required; the remaining values show their defaults.

Optional LangFuse environment variables can be used by the `CallbackHandler` in the agent endpoint.

## Installation

Run the following from `ai_assistant/`:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Start PostgreSQL:

```bash
docker compose up -d db
```

Apply migrations:

```bash
alembic upgrade head
```

Index the Markdown knowledge base:

```bash
python scripts/index_documents.py
```

Start the API:

```bash
uvicorn app.main:app --reload
```

The API is available at `http://127.0.0.1:8000`.

Interactive API documentation:

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI schema: `http://127.0.0.1:8000/openapi.json`

## API

### `POST /ask`

Returns an answer, source chunk IDs, and whether human support is recommended.

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"How do I reset my password?"}'
```

### `POST /ask/stream`

Streams the answer as server-sent events.

```bash
curl -N -X POST http://127.0.0.1:8000/ask/stream \
  -H "Content-Type: application/json" \
  -d '{"question":"How do I cancel a subscription?"}'
```

### `POST /agent`

Runs the tool-enabled support agent. Use a stable `thread_id` to retain the conversation and associate support tickets with a thread.

```bash
curl -X POST http://127.0.0.1:8000/agent \
  -H "Content-Type: application/json" \
  -d '{"question":"Create a support ticket for an account login problem","thread_id":"demo-thread-1"}'
```

The agent can search the knowledge base, inspect demo billing information, and create support tickets.

### `POST /workflow`

Classifies the question as `knowledge` or `billing`, retrieves the relevant context, and generates a response.

```bash
curl -X POST http://127.0.0.1:8000/workflow \
  -H "Content-Type: application/json" \
  -d '{"question":"What is my subscription status?"}'
```

## Database and migrations

The Compose database is published on `127.0.0.1:55432` with:

- Database: `ai_course`
- User: `course`
- Password: `course`

Inspect migration status or create a migration:

```bash
alembic current
alembic upgrade head
alembic revision --autogenerate -m "describe the change"
```

The migrations create the vector document chunks table, an HNSW cosine index, and the support tickets table.
