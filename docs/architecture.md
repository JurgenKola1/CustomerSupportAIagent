# Architecture

## Request flow

```
Browser (chat widget)
    │
    │  POST /chat  { message, history, session_id }
    ▼
Flask (backend/routes/chat.py)
    │
    ├─► Knowledge (backend/services/knowledge.py)
    │       Pinecone similarity search on user message
    │
    ├─► Agent (backend/services/agent.py)
    │       └─► Prompt (prompts/support_assistant.txt)
    │       └─► OpenAI GPT-4o-mini → reply
    │
    └─► Conversations (backend/services/conversations.py)
            SQLite: save user + assistant messages
```

## Components

| Layer | Location | Role |
|-------|----------|------|
| **Frontend** | `frontend/templates/` | Site + chat widget + admin pages |
| **Chat API** | `backend/routes/chat.py` | `/chat` endpoint |
| **Agent** | `backend/services/agent.py` | RAG + reply generation |
| **Knowledge** | `backend/services/knowledge.py` | Embed + Pinecone query |
| **Conversations** | `backend/services/conversations.py` | Get/create session, save messages |
| **Prompts** | `prompts/support_assistant.txt` | System instructions for the LLM |
| **Database** | SQLite `conversations` + `messages` tables (`instance/master_menu.db`) | Chat history |

## Data stores

| Data | Where |
|------|-------|
| Menu, hours, policies (RAG) | Pinecone index (from `data/restaurant_info.txt`) |
| Chat history | SQLite file `instance/master_menu.db` (local) |

Pinecone and SQLite are separate. Changing menu text requires `scripts/ingest.py`. Conversations do not use Pinecone.

## Design choices

- **RAG** keeps answers grounded in your business documents.
- **session_id** from the browser groups messages into one conversation without login.
- **Every turn is saved** — staff can review what customers actually asked.
