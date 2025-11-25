import json
from json.decoder import JSONDecodeError
from pathlib import Path
from typing import Any

from settings import settings

CHATS_HISTORY: dict[str, list[dict[str, Any]]] = {}


def _get_context_path(key: str) -> Path:
    base_dir = Path(settings.history_storage_dir)

    safe_key = "".join(c for c in key if c.isalnum() or c in ("-", "_")).rstrip()
    if not safe_key:
        safe_key = "default"

    return base_dir / f"{safe_key}.json"


def _save_context(key: str) -> bool:
    try:
        context = CHATS_HISTORY.get(key)
        if context is None:
            return False

        path = _get_context_path(key)
        serialized = json.dumps(context, ensure_ascii=False, indent=2)

        temp_path = path.with_suffix(".tmp")
        with open(temp_path, "w", encoding="utf-8") as file:
            file.write(serialized)

        temp_path.replace(path)
        return True

    except Exception:
        return False


def _load_context(key: str) -> list[dict[str, Any]]:
    try:
        path = _get_context_path(key)

        if not path.exists():
            return []

        with open(path, "r", encoding="utf-8") as file:
            content = file.read().strip()

        if not content:
            return []

        messages = json.loads(content)

        if not isinstance(messages, list):
            return []

        valid_messages = []
        for msg in messages:
            if isinstance(msg, dict):
                valid_messages.append(msg)

        return valid_messages

    except JSONDecodeError:
        _force_initialize_context(key)
        return []
    except Exception:
        return []


def _force_initialize_context(key: str):
    try:
        path = _get_context_path(key)
        with open(path, "w", encoding="utf-8") as file:
            file.write("[]")
    except Exception:
        pass


def get_context(key: str) -> list[dict[str, Any]]:
    if key not in CHATS_HISTORY:
        messages = _load_context(key)
        CHATS_HISTORY[key] = messages

    return CHATS_HISTORY[key]


def append_context(key: str, message: dict[str, Any]):
    context = get_context(key)
    context.append(message)
    CHATS_HISTORY[key] = context
    _save_context(key)


def append_context_multiple(key: str, messages: list[dict[str, Any]]):
    context = get_context(key)
    for message in messages:
        context.append(message)
    CHATS_HISTORY[key] = context
    _save_context(key)


def append_bulk_context(key: str, messages: list[dict[str, Any]]):
    context = get_context(key)
    context.extend(messages)
    CHATS_HISTORY[key] = context
    _save_context(key)


def clear_context(key: str):
    CHATS_HISTORY[key] = []
    _save_context(key)


def delete_context(key: str):
    try:
        path = _get_context_path(key)
        if path.exists():
            path.unlink()
        if key in CHATS_HISTORY:
            del CHATS_HISTORY[key]
        return True
    except Exception:
        return False


def get_all_context_keys() -> list[str]:
    base_dir = Path(settings.history_storage_dir)
    if not base_dir.exists():
        return []

    keys = []
    for file_path in base_dir.glob("*.json"):
        if file_path.is_file():
            keys.append(file_path.stem)

    return keys


def context_exists(key: str) -> bool:
    path = _get_context_path(key)
    return path.exists()


def get_context_count(key: str) -> int:
    context = get_context(key)
    return len(context)
