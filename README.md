# Master Menu — Restaurant Order Agent

Sample project for **Building Business AI Agents** — a **Master Menu** demo restaurant site with an AI assistant that answers questions from your knowledge base and saves confirmed orders to a **local SQLite database** (no PostgreSQL or database server install required).

## What it does

- **Public site** with menu, hours, and a floating chat widget
- **RAG** — answers from `data/restaurant_info.txt` via Pinecone, not guesswork
- **Order flow** — collects name, phone, items, type, note; saves on confirmation
- **Admin** — view, delete, or clear orders at `/admin/orders`

## What you need (and what you do not)

| Required | Not required |
|----------|----------------|
| Python 3.11+ | PostgreSQL |
| OpenAI API key | pgAdmin |
| Pinecone API key | `psycopg2` or any DB server install |

Orders live in one file: **`instance/master_menu.db`** (created automatically).

## Main features

| Feature | Technology |
|---------|------------|
| Web app | Flask |
| Chat + extraction | OpenAI GPT-4o-mini (structured output) |
| Knowledge search | OpenAI embeddings + Pinecone |
| **Orders storage** | **SQLite** + SQLAlchemy |
| Schema migrations | Flask-Migrate (Alembic) |

## Project layout

```
├── app.py                      # Start the server
├── requirements.txt
├── .env.example                # API keys (copy to .env)
├── instance/                   # SQLite database file (created on migrate)
│   └── master_menu.db          # Orders table lives here
├── data/                       # Business knowledge (text)
├── prompts/                    # LLM system prompt
├── frontend/templates/         # Website + admin HTML
├── backend/
│   ├── config.py               # Paths, SQLite default, model names
│   ├── models.py               # Order model
│   ├── routes/                 # chat, admin, API, pages
│   └── services/               # agent, orders, knowledge (RAG)
├── scripts/ingest.py           # Load data/ → Pinecone
├── migrations/                 # SQLite schema (flask db upgrade)
└── docs/                       # Setup, architecture, guides
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (use source .venv/bin/activate on Mac/Linux)

pip install -r requirements.txt
copy .env.example .env          # add OPENAI_API_KEY and PINECONE_API_KEY only

set FLASK_APP=app.py            # Windows CMD (PowerShell: $env:FLASK_APP="app.py")
flask db upgrade                # creates instance/master_menu.db + orders table

python scripts/ingest.py        # load menu/hours into Pinecone
python app.py
```

Open http://127.0.0.1:5000 · Admin: http://127.0.0.1:5000/admin/orders

Full steps: **[docs/setup.md](docs/setup.md)**

## How the agent works

```
User → Frontend → POST /chat → Agent
                                  ├─ Pinecone (context from data/)
                                  ├─ prompts/order_assistant.txt
                                  └─ OpenAI → reply + order draft
                                        └─ SQLite file (on confirm)
```

Details: **[docs/how-it-works.md](docs/how-it-works.md)** · **[docs/architecture.md](docs/architecture.md)** · **[docs/tools-and-technologies.md](docs/tools-and-technologies.md)**

## Example usage

**Questions:** “Are you open Sunday?” “How much is the margherita pizza?”

**Order:**

1. “I want two pepperoni pizzas for pickup”
2. “John Smith, 978-555-1234”
3. “Yes, confirm” → order saved to SQLite; visible under **Admin orders**

## Important files

| File | Role |
|------|------|
| `instance/master_menu.db` | SQLite database (orders) — do not commit to git |
| `prompts/order_assistant.txt` | Agent instructions |
| `data/restaurant_info.txt` | Knowledge for Pinecone (RAG) |
| `backend/services/agent.py` | Chat + order extraction |
| `backend/services/knowledge.py` | Pinecone search |
| `backend/services/orders.py` | Save orders to SQLite |
| `backend/routes/chat.py` | `/chat` API |
| `scripts/ingest.py` | Index knowledge into Pinecone |

Customize: **[docs/customization.md](docs/customization.md)**

## License

Use and adapt for learning and the book companion materials. Remove real API keys before sharing publicly.
