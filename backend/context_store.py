"""Persistent context storage for the CAG module."""

import json
import threading
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONTEXT_PATH = PROJECT_ROOT / "data" / "context_memory.json"


class ContextStore:
    """Stores and retrieves user context in a local JSON file."""

    _lock = threading.Lock()

    def __init__(self, path=DEFAULT_CONTEXT_PATH):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def _load_data(self):
        if not self.path.exists():
            return {}

        try:
            with open(self.path, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, dict) else {}
        except json.JSONDecodeError:
            return {}

    def _save_data(self, data):
        temp_path = self.path.with_suffix(".tmp")
        with open(temp_path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        temp_path.replace(self.path)

    def save(self, user_id, key, value):
        """Save or update a context item for a user."""
        if not user_id or not key:
            return False

        item = {"key": key, "value": value}

        with self._lock:
            data = self._load_data()
            user_context = data.setdefault(user_id, [])

            for index, existing_item in enumerate(user_context):
                if existing_item.get("key") == key:
                    user_context[index] = item
                    break
            else:
                user_context.append(item)

            data[user_id] = user_context
            self._save_data(data)

        return True

    def list_for_user(self, user_id):
        """Return all context items saved for a user."""
        if not user_id:
            return []

        with self._lock:
            data = self._load_data()
            return list(data.get(user_id, []))