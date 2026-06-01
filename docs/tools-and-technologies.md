# Project Name: Master Menu — Restaurant Order Agent

A demo restaurant website with an AI assistant that answers questions from a knowledge base (Pinecone) and saves confirmed orders to a **local SQLite** database file. This project does **not** use PostgreSQL. This document lists every major tool, library, API, and service used.

---

## Tools and Technologies Used

| Name | Type | What It Is | What It Is Used For | How It Is Used In This Project | Files Used | Why It Was Needed |
|------|------|------------|---------------------|--------------------------------|------------|-------------------|
| **Python** | Programming language | A general-purpose language widely used for web apps and AI | Building backends, scripts, and integrations | Runs the entire server, agent logic, and ingest script | `app.py`, `backend/**`, `scripts/ingest.py` | Core runtime for the project |
| **Flask** | Backend framework | A lightweight Python web framework | HTTP routes, request/response handling, HTML rendering | Creates the app, registers blueprints, serves pages and JSON APIs | `app.py`, `backend/app.py`, `backend/routes/**` | Simple way to expose `/chat`, admin pages, and the public site |
| **Flask Blueprints** | Flask feature | A way to organize routes into modules | Splitting routes by area (chat, admin, API) | `pages`, `chat`, `admin`, and `api` blueprints registered in `register_routes()` | `backend/routes/*.py`, `backend/routes/__init__.py` | Keeps the codebase teachable and easy to navigate |
| **Jinja2** | Template engine | Flask’s default engine for HTML templates | Rendering dynamic pages on the server | Renders `index.html` and `admin/orders.html` with order data | `backend/routes/pages.py`, `backend/routes/admin.py`, `frontend/templates/**` | Admin table and site HTML are generated server-side |
| **HTML5 / CSS3** | Frontend markup & styling | Standard web technologies for structure and design | Building pages and layout | Restaurant homepage, chat widget UI, admin orders table | `frontend/templates/index.html`, `frontend/templates/admin/orders.html` | No separate frontend build step; easy for readers to follow |
| **JavaScript (Fetch API)** | Frontend language / browser API | Client-side logic and HTTP calls from the browser | Sending chat messages without full page reloads | Posts JSON to `POST /chat`, tracks history and order draft | `frontend/templates/index.html` | Powers the floating chat widget |
| **Google Fonts (CDN)** | External web service | Hosted web fonts (Cormorant Garamond, DM Sans) | Typography for a polished restaurant look | Linked in `<head>` of the public site | `frontend/templates/index.html` | Visual branding for the demo site (loads from the internet when online) |
| **Unsplash (CDN)** | External image CDN | Stock photography hosting | Hero background image on the homepage | CSS `background-image` URL in the hero section | `frontend/templates/index.html` | Demo restaurant atmosphere without bundling image files |
| **Flask-SQLAlchemy** | Python library | ORM integration between Flask and SQLAlchemy | Defining models and querying the database in Python | `db` object, `Order` model, queries in admin and chat save flow | `backend/extensions.py`, `backend/models.py`, `backend/routes/**`, `backend/services/orders.py` | Clean database access without raw SQL in most code |
| **SQLAlchemy** | Python library (dependency) | SQL toolkit and ORM | Table mapping, sessions, queries | Underpins Flask-SQLAlchemy and migration metadata | `backend/models.py`, `migrations/**` (via Alembic) | Industry-standard DB layer for Python |
| **Flask-Migrate** | Python library | Flask wrapper around Alembic | Versioned database schema changes | `migrate` object; `flask db migrate` / `flask db upgrade` | `backend/extensions.py`, `backend/app.py`, `migrations/**` | Safe way to evolve the `orders` table across environments |
| **Alembic** | Python library (dependency) | Database migration tool for SQLAlchemy | Generating and applying schema revision scripts | Migration files under `migrations/versions/` | `migrations/env.py`, `migrations/versions/*.py` | Creates and updates the `orders` table schema |
| **SQLite** | Embedded database | A file-based SQL database built into Python | Persistent storage for confirmed orders | Database file `instance/master_menu.db`, `orders` table | `backend/models.py`, `backend/config.py`, all routes/services that read/write `Order` | No separate database install; ideal for local demos and book readers |
| **python-dotenv** | Python library | Loads key-value pairs from `.env` into the environment | Keeping API keys and DB URL out of source code | `load_dotenv()` at app and service startup | `backend/app.py`, `backend/services/agent.py`, `backend/services/knowledge.py`, `scripts/ingest.py` | Secrets stay in `.env` (gitignored), not in the repo |
| **OpenAI API** | Cloud AI API | Hosted models for chat and embeddings | Natural language replies and vector embeddings | Chat: **gpt-4o-mini**; embeddings: **text-embedding-3-small** | `backend/services/agent.py`, `backend/services/knowledge.py` | Powers conversation and semantic search without self-hosting models |
| **OpenAI GPT-4o-mini** | AI model | A cost-efficient OpenAI chat model | Generating assistant replies and structured order JSON | `ChatOpenAI(model="gpt-4o-mini")` with structured output | `backend/services/agent.py`, `backend/config.py` | Balances quality and cost for a teaching demo |
| **OpenAI text-embedding-3-small** | AI model | OpenAI embedding model (1536 dimensions) | Turning text into vectors for similarity search | `OpenAIEmbeddings(model="text-embedding-3-small")` | `backend/services/knowledge.py`, `backend/config.py` | Must match Pinecone index dimension (1536) |
| **LangChain (langchain-core)** | Python library | Shared abstractions for LLM apps | Messages, documents, structured chains | `HumanMessage`, `SystemMessage`, `Document`, etc. | `backend/services/agent.py`, `scripts/ingest.py` | Standard message types and document objects for RAG |
| **langchain-openai** | Python library | LangChain integrations for OpenAI | Chat model and embeddings wrappers | `ChatOpenAI`, `OpenAIEmbeddings` | `backend/services/agent.py`, `backend/services/knowledge.py` | Less boilerplate than calling OpenAI REST API directly |
| **langchain-pinecone** | Python library | LangChain integration for Pinecone | Vector store upsert and similarity search | `PineconeVectorStore.from_documents`, `similarity_search` | `backend/services/knowledge.py` | Connects embeddings to Pinecone in a few lines |
| **langchain-text-splitters** | Python library | Text chunking utilities | Splitting long knowledge files for indexing | `RecursiveCharacterTextSplitter` (400 chars, 80 overlap) | `scripts/ingest.py` | RAG works better on smaller chunks than one huge file |
| **Pinecone** | Vector database (cloud service) | Hosted store for embeddings and similarity search | Knowledge retrieval (RAG) for menu/hours/policies | Index `restaurant-support`, cosine metric, serverless spec | `backend/services/knowledge.py`, `scripts/ingest.py` | Fast semantic search over `data/restaurant_info.txt` |
| **pinecone (Python SDK)** | Python library | Official Pinecone client | Create index, delete vectors, low-level index API | `Pinecone()`, `ServerlessSpec`, `Index.delete(delete_all=True)` | `backend/services/knowledge.py` | Index management and full clear before re-ingest |
| **Pydantic** | Python library (dependency) | Data validation and structured schemas | Typed models for LLM structured output | `ChatTurnResult`, `OrderDraftUpdate` define reply + order fields | `backend/services/agent.py` | Reliable JSON-shaped responses from the model (intent, draft, confirm flag) |
| **RAG (pattern)** | Architecture pattern | Retrieval-Augmented Generation | Grounding LLM answers in your own documents | User question → embed → Pinecone top-k chunks → injected into system prompt | `backend/services/knowledge.py`, `backend/services/agent.py`, `prompts/order_assistant.txt` | Answers menu/hours from your file, not model guesswork |
| **Structured output (pattern)** | AI integration pattern | Forcing the model to return a defined schema | Separating user-facing `reply` from machine-readable order fields | `.with_structured_output(ChatTurnResult)` on the chat model | `backend/services/agent.py` | Enables order extraction and confirmation in one LLM call |
| **Flask development server** | Dev runtime (Werkzeug) | Built-in HTTP server for local development | Running the app on port 5000 | `python app.py` or `flask run --host=0.0.0.0` | `app.py` | Local testing; not intended for production load |

---

## Environment Variables

| Variable Name | What It Is Used For | Where It Is Used |
|---------------|---------------------|------------------|
| `DATABASE_URL` | Optional SQLite path (default: `instance/master_menu.db`) | `backend/app.py` (SQLAlchemy config), Flask-Migrate / Alembic via app context |
| `OPENAI_API_KEY` | Authenticates requests to OpenAI (chat + embeddings) | `backend/routes/chat.py` (presence check), `langchain-openai` clients in `agent.py` and `knowledge.py` |
| `PINECONE_API_KEY` | Authenticates requests to Pinecone | `backend/routes/chat.py` (presence check), `backend/services/knowledge.py` |
| `PINECONE_INDEX_NAME` | Name of the Pinecone index to use (default: `restaurant-support`) | `backend/services/knowledge.py` |
| `PINECONE_CLOUD` | Cloud provider when **creating** a new index (default: `aws`) | `backend/services/knowledge.py` (`ensure_index_exists`) |
| `PINECONE_REGION` | Region when **creating** a new index (default: `us-east-1`) | `backend/services/knowledge.py` (`ensure_index_exists`) |

Template (no real values): see `.env.example` at the project root.

---

## Short Project Flow

1. **Visitor** opens the restaurant site (`frontend/templates/index.html`) and types in the chat widget.

2. **Browser** sends `POST /chat` with the message, conversation history, and current order draft (`backend/routes/chat.py`).

3. **Knowledge service** embeds the question with **OpenAI embeddings** and searches **Pinecone** for relevant chunks from `data/restaurant_info.txt` (`backend/services/knowledge.py`).

4. **Agent service** builds a system prompt from `prompts/order_assistant.txt`, adds context + draft, and calls **OpenAI GPT-4o-mini** for a structured reply (`backend/services/agent.py`).

5. **Chat route** returns the reply and updated draft. If the user confirmed and all required fields are present, **order service** saves a row to **SQLite** (`backend/services/orders.py`, `backend/models.py`).

6. **Browser** shows the message and updates the “order in progress” panel; on confirm, shows success text.

7. **Staff** open `/admin/orders` to view, delete, or clear orders (`backend/routes/admin.py`, `frontend/templates/admin/orders.html`).

**One-line summary:**

User message → frontend `fetch` → Flask `/chat` → Pinecone (context) + prompt file + OpenAI (reply & order fields) → optional SQLite save → JSON response → chat UI; knowledge is loaded separately via `python scripts/ingest.py` into Pinecone.

---

## Related documentation

- [architecture.md](architecture.md) — component diagram and design choices  
- [setup.md](setup.md) — install and run instructions  
- [how-it-works.md](how-it-works.md) — conversation and order flow  
- [customization.md](customization.md) — changing data, prompts, and UI  
