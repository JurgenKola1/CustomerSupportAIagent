"""App-wide paths and settings (non-secret). Secrets live in .env."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INSTANCE_DIR = PROJECT_ROOT / "instance"
SQLITE_PATH = INSTANCE_DIR / "master_menu.db"

DATA_DIR = PROJECT_ROOT / "data"
PROMPTS_DIR = PROJECT_ROOT / "prompts"
FRONTEND_DIR = PROJECT_ROOT / "frontend"

KNOWLEDGE_FILE = DATA_DIR / "restaurant_info.txt"
SUPPORT_ASSISTANT_PROMPT = PROMPTS_DIR / "support_assistant.txt"

RESTAURANT_NAME = "Master Menu"
CHAT_MODEL = "gpt-4o-mini"
EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIMENSION = 1536


def default_database_url() -> str:
    """SQLite file in instance/ — no separate database server required."""
    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)
    return f"sqlite:///{SQLITE_PATH.as_posix()}"
