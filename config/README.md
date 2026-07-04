# Configuration

Secrets live in **`.env`** at the project root (copy from `.env.example`). Never commit `.env` to git.

## API keys (required)

- `OPENAI_API_KEY` — chat replies and embeddings
- `PINECONE_API_KEY` — knowledge search (RAG)

## Database (SQLite — optional in `.env`)

This project uses **SQLite**, not PostgreSQL. By default, no `DATABASE_URL` is needed.

| Setting | Default |
|---------|---------|
| Database file | `instance/master_menu.db` |
| Tables | `conversations`, `messages` |
| Set in code | `backend/config.py` → `default_database_url()` |

Optional override in `.env`:

```env
DATABASE_URL=sqlite:///instance/master_menu.db
```

Non-secret app settings (business name, AI model names, file paths) are in **`backend/config.py`**.

See **`docs/setup.md`** for full install steps.
