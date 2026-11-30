import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

QUEUE_FILE   = DATA_DIR / "queue.json"
HISTORY_FILE = DATA_DIR / "history.json"
LOG_FILE     = LOGS_DIR / "poster.log"

load_dotenv(BASE_DIR / ".env")

URL   = os.getenv("MASTODON_INSTANCE_URL")
TOKEN = os.getenv("MASTODON_ACCESS_TOKEN")

if not URL or not TOKEN:
    raise ValueError(
        "MASTODON_INSTANCE_URL or MASTODON_ACCESS_TOKEN is missing. Check your .env file."
    )