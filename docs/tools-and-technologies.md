# Project Name: Master Menu — Customer Support Agent

A demo restaurant website with an AI assistant that answers questions from a knowledge base (Pinecone) and saves chat conversations to a **local SQLite** database file. This project does **not** use PostgreSQL. This document lists every major tool, library, API, and service used.

---

## Tools and Technologies Used

| Name | Type | What It Is | What It Is Used For | How It Is Used In This Project | Files Used | Why It Was Needed |
|------|------|------------|---------------------|--------------------------------|------------|-------------------|
| **Python** | Programming language | A general-purpose language widely used for web apps and AI | Building backends, scripts, and integrations | Runs the entire server, agent logic, and ingest script | `app.py`, `backend/**`, `scripts/ingest.py` | Core runtime for the project |
| **Flask** | Backend framework | A lightweight Python web framework | HTTP routes, request/response handling, HTML rendering | Creates the app, registers blueprints, serves pages and JSON APIs | `app.py`, `backend/app.py`, `backend/routes/**` | Simple way to expose `/chat`, admin pages, and the public site |
| **Flask Blueprints** | Flask feature | A way to organize routes into modules | Splitting routes by area (chat, admin, API) | `pages`, `chat`, `admin`, and `api` blueprints registered in `register_routes()` | `backend/routes/*.py`, `backend/routes/__init__.py` | Keeps the codebase teachable and easy to navigate |
| **Jinja2** | Template engine | Flask’s default engine for HTML templates | Rendering dynamic pages on the server | Renders `index.html` and admin conversation pages | `backend/routes/pages.py`, `backend/routes/admin.py`, `frontend/templates/**` | Admin and site HTML are generated server-side |
| **HTML5 / CSS3** | Frontend markup & styling | Standard web technologies for structure and design | Building pages and layout | Restaurant homepage, chat widget UI, admin conversation list | `frontend/templates/index.html`, `frontend/templates/admin/**` | No separate frontend build step; easy for readers to follow |
| **JavaScript (Fetch API)** | Frontend language / browser API | Client-side logic and HTTP calls from the browser | Sending chat messages without full page reloads | Posts JSON to `POST /chat`, tracks history and `session_id` | `frontend/templates/index.html` | Powers the floating chat widget |
| **Flask-SQLAlchemy** | Python library | ORM integration between Flask and SQLAlchemy | Defining models and querying the database in Python | `db` object, `Conversation` + `Message` models | `backend/extensions.py`, `backend/models.py`, `backend/routes/**`, `backend/services/conversations.py` | Clean database access without raw SQL in most code |
| **SQLite** | Embedded database | A file-based SQL database built into Python | Persistent storage for chat history | Database file `instance/master_menu.db` | `backend/models.py`, `backend/config.py` | No separate database install; ideal for local demos and book readers |
| **OpenAI API** | Cloud AI API | Hosted models for chat and embeddings | Natural language replies and vector embeddings | Chat: **gpt-4o-mini**; embeddings: **text-embedding-3-small** | `backend/services/agent.py`, `backend/services/knowledge.py` | Powers conversation and semantic search |
| **Pinecone** | Vector database (cloud service) | Hosted store for embeddings and similarity search | Knowledge retrieval (RAG) for menu/hours/policies | Index `restaurant-support` | `backend/services/knowledge.py`, `scripts/ingest.py` | Fast semantic search over `data/restaurant_info.txt` |
| **RAG (pattern)** | Architecture pattern | Retrieval-Augmented Generation | Grounding LLM answers in your own documents | User question → embed → Pinecone top-k chunks → injected into system prompt | `backend/services/knowledge.py`, `backend/services/agent.py`, `prompts/support_assistant.txt` | Answers menu/hours from your file, not model guesswork |

---

## Short Project Flow

1. **Visitor** opens the site and types in the chat widget.
2. **Browser** sends `POST /chat` with message, history, and `session_id`.
3. **Knowledge service** searches Pinecone for relevant chunks.
4. **Agent service** builds a prompt from `prompts/support_assistant.txt` and calls OpenAI.
5. **Chat route** saves user + assistant messages to SQLite.
6. **Staff** open `/admin/conversations` to review chat history.

---

## Related documentation

- [architecture.md](architecture.md) — component diagram and design choices  
- [setup.md](setup.md) — install and run instructions  
- [how-it-works.md](how-it-works.md) — conversation flow  
- [customization.md](customization.md) — changing data, prompts, and UI  
