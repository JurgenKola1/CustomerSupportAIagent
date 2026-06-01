# Business knowledge (for Pinecone / RAG)

Plain-text files here describe **Master Menu** — menu, hours, policies, etc.

| File | Role |
|------|------|
| `restaurant_info.txt` | Loaded into **Pinecone** by `scripts/ingest.py` |

This is **not** the orders database. Orders are stored separately in **SQLite** (`instance/master_menu.db`).

After editing:

```bash
python scripts/ingest.py
```
