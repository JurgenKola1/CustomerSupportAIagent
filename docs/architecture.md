# Architecture

## High-level flow

```
User (browser)
    │
    ▼
Frontend (HTML + JavaScript in frontend/templates/)
    │  POST /chat  { message, history, order_draft }
    ▼
Backend (Flask routes in backend/routes/)
    │
    ├─► Agent (backend/services/agent.py)
    │       │
    │       ├─► Knowledge (backend/services/knowledge.py)
    │       │       OpenAI embeddings → Pinecone similarity search
    │       │       Context chunks from data/restaurant_info.txt
    │       │
    │       └─► Prompt (prompts/order_assistant.txt)
    │               + OpenAI gpt-4o-mini (structured JSON reply)
    │
    └─► Orders (backend/services/orders.py)
            SQLite when user confirms order
```

## Components

| Layer | Location | Responsibility |
|-------|----------|----------------|
| **Frontend** | `frontend/templates/` | UI, chat widget, calls `/chat` |
| **API routes** | `backend/routes/` | HTTP endpoints |
| **Agent** | `backend/services/agent.py` | Conversation + order extraction |
| **Knowledge** | `backend/services/knowledge.py` | RAG over Pinecone |
| **Orders** | `backend/services/orders.py` | Draft merge, save to DB |
| **Data** | `data/restaurant_info.txt` | Source text for vectors |
| **Prompts** | `prompts/order_assistant.txt` | System instructions for the LLM |
| **Database** | SQLite `orders` table (`instance/master_menu.db`) | Confirmed orders |

## Storage split (important for readers)

| Data | Where it lives |
|------|----------------|
| Menu, hours, policies (RAG) | Pinecone (cloud) — loaded from `data/restaurant_info.txt` |
| Confirmed orders | SQLite file `instance/master_menu.db` (local) |

Pinecone and SQLite are separate. Changing menu text requires `scripts/ingest.py`. Orders do not use Pinecone.

## Design choices (for teaching)

- **SQLite** keeps setup simple — no database server install for book readers.
- **RAG** answers menu/hours questions from your own files, not from model memory alone.
- **Structured output** (Pydantic via LangChain) separates “what to say” from “what order fields we captured.”
- **Order draft** is passed each request so the server stays stateless; the browser holds draft JSON.
- **Confirm before save** — orders are saved to SQLite only when the user agrees and required fields are filled.
