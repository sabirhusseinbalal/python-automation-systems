import json
from config import HISTORY_FILE
from logger import logger


def load_data(file_path):
    if not file_path.exists():
        return []
    try:
        with file_path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(f"Warning: {file_path.name} was corrupted and reset. See log.")
        logger.error("Corrupted file: %s — resetting to empty.", file_path)
        return []


def save_data(items, file_path):
    with file_path.open("w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)


def append_history(record):
    history = load_data(HISTORY_FILE)
    history.append(record)
    save_data(history, HISTORY_FILE)