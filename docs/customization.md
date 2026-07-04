# Customization

## Change the business name

Edit **`backend/config.py`** → `RESTAURANT_NAME`.

## Change what the agent says

Edit **`prompts/support_assistant.txt`** — tone, rules, what to do when info is missing.

## Change the knowledge base

Edit **`data/restaurant_info.txt`**, then re-run:

```bash
python scripts/ingest.py
```

## Change the website look

Main page: **`frontend/templates/index.html`**.

Admin pages: **`frontend/templates/admin/`**.

## Change conversation storage (SQLite)

Conversations are stored in **`instance/master_menu.db`** (SQLite). No PostgreSQL setup is involved.

- **Models:** `backend/models.py`
- **Save logic:** `backend/services/conversations.py`
- **Admin UI:** `frontend/templates/admin/conversations.html`
- **Reset all data:** delete `instance/master_menu.db` and run `flask db upgrade`.
