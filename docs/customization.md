# Customization

## Change the business knowledge

1. Edit `data/restaurant_info.txt` (menu, hours, address, policies).
2. Run `python scripts/ingest.py` to refresh Pinecone.

Add more `.txt` files under `data/` by extending `scripts/ingest.py` to load multiple files.

## Change how the agent behaves

Edit **`prompts/order_assistant.txt`** — tone, rules, what to collect, when to confirm.

Model and restaurant name defaults are in **`backend/config.py`**:

```python
RESTAURANT_NAME = "Master Menu"
CHAT_MODEL = "gpt-4o-mini"
```

## Change the website look

Edit **`frontend/templates/index.html`** — layout, colors, hero, chat widget.

Admin table: **`frontend/templates/admin/orders.html`**.

## Change order storage (SQLite)

Orders are stored in **`instance/master_menu.db`** (SQLite). No PostgreSQL setup is involved.

- **Schema:** edit `backend/models.py`, then `flask db migrate` and `flask db upgrade`.
- **Save logic:** `backend/services/orders.py`.
- **API:** `backend/routes/api.py` (manual POST) and `backend/routes/chat.py` (chat flow).
- **Reset all orders:** delete `instance/master_menu.db` and run `flask db upgrade`.

## Swap vector database or LLM

| Piece | File to change |
|-------|----------------|
| Embeddings / Pinecone | `backend/services/knowledge.py` |
| Chat model | `backend/config.py` + `backend/services/agent.py` |
| Retrieval count | `search_relevant_context(..., k=4)` in `knowledge.py` |

## Embed as a widget on another site

The chat panel in `index.html` is a floating widget pattern. For other domains you need a deployed HTTPS URL and CORS on `/chat`. See the book chapter on deployment for details.
