# Setup

## Prerequisites

- **Python 3.11+**
- **[OpenAI API key](https://platform.openai.com/)** — chat and embeddings
- **[Pinecone API key](https://app.pinecone.io/)** — knowledge search (RAG)

**SQLite** is used for conversation history. It is built into Python — you do **not** install PostgreSQL, pgAdmin, or any database server.

---

## 1. Clone and install

```bash
cd CostumerSupportAgent
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

---

## 2. Environment variables

```bash
copy .env.example .env   # Windows
cp .env.example .env     # macOS / Linux
```

Edit `.env` — you only need your API keys:

| Variable | Required? | Description |
|----------|-----------|-------------|
| `OPENAI_API_KEY` | Yes | OpenAI secret key |
| `PINECONE_API_KEY` | Yes | Pinecone secret key |
| `PINECONE_INDEX_NAME` | No | Default: `restaurant-support` |
| `DATABASE_URL` | No | Optional. If omitted, SQLite uses `instance/master_menu.db` |

You do **not** need a `DATABASE_URL` with username, password, or host — that was only for older PostgreSQL setups.

---

## 3. Create the SQLite database

This creates `instance/master_menu.db` and the `conversations` + `messages` tables:

```bash
# Windows PowerShell
$env:FLASK_APP = "app.py"
flask db upgrade

# Windows CMD
set FLASK_APP=app.py
flask db upgrade

# macOS / Linux
export FLASK_APP=app.py
flask db upgrade
```

To reset conversations completely, delete `instance/master_menu.db` and run `flask db upgrade` again.

If `flask db upgrade` reports an unknown revision, delete `instance/master_menu.db` and run `flask db upgrade` again (fresh schema).

---

## 4. Load knowledge into Pinecone

```bash
python scripts/ingest.py
```

Run again whenever you change files in `data/`.

---

## 5. Run locally

```bash
python app.py
```

Or:

```bash
flask run --host=0.0.0.0 --port=5000
```

Open:

- Site: http://127.0.0.1:5000
- Admin conversations: http://127.0.0.1:5000/admin/conversations

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `No knowledge found in Pinecone` | Run `python scripts/ingest.py` |
| Chat 500 on first message | Check `OPENAI_API_KEY` and `PINECONE_API_KEY` in `.env` |
| `flask db upgrade` fails / corrupt DB | Delete `instance/master_menu.db`, run `flask db upgrade` again |
| Admin shows no conversations | Send a test message in the chat widget |
| Wrong time on messages | Restart Flask after code updates; times use your PC’s local timezone |

---

## Where is the database?

| Item | Location |
|------|----------|
| SQLite file | `instance/master_menu.db` |
| Tables | `conversations`, `messages` |
| View in admin | http://127.0.0.1:5000/admin/conversations |

The `instance/` folder is gitignored (your local data stays on your machine).
