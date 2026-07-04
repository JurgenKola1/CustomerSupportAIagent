# Scripts

| Script | Command | Purpose |
|--------|---------|---------|
| `ingest.py` | `python scripts/ingest.py` | Chunk `data/restaurant_info.txt` and upload to Pinecone for RAG |

Run from the **project root** after changing files in `data/`.

The chat agent reads from Pinecone at runtime; conversations are saved separately in SQLite (`instance/master_menu.db`).
