from app.cache.redis_cache import set_json, get_json, delete_key


def _key(session_id: str):
    return f"session:{session_id}:history"


def add_message(session_id: str, role: str, content: str):
    history = get_json(_key(session_id)) or []

    history.append({
        "role": role,
        "content": content
    })

    set_json(_key(session_id), history, ttl_seconds=3600)


def get_history(session_id: str):
    return get_json(_key(session_id)) or []


def clear_history(session_id: str):
    delete_key(_key(session_id))