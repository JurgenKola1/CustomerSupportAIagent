# Business knowledge (for Pinecone / RAG)

Plain-text file with your business knowledge — hours, services, policies, FAQs, etc.

| File | Role |
|------|------|
| `business_info.txt` | Loaded into **Pinecone** by `scripts/ingest.py` |

This is **not** the conversations database. Chat history is stored separately in **SQLite** (`instance/master_menu.db`).

After editing:

```bash
python scripts/ingest.py
```

Swap this file (or add more `.txt` files and update `scripts/ingest.py`) to adapt the agent for another business.
