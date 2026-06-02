from app.cache.redis_cache import set_json, get_json, delete_key


def _key(session_id: str):
    return f"session:{session_id}:pending"


def save_pending(session_id: str, pending: dict):
    set_json(_key(session_id), pending)


def get_pending(session_id: str):
    return get_json(_key(session_id))


def clear_pending(session_id: str):
    delete_key(_key(session_id))

# SESSION = {}


# def save_pending(session_id: str, pending: dict):
#     SESSION[session_id] = pending


# def get_pending(session_id: str):
#     return SESSION.get(session_id)


# def clear_pending(session_id: str):
#     SESSION.pop(session_id, None)