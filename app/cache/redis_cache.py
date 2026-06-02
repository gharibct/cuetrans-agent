import json
import redis

from app.config import REDIS_HOST, REDIS_PORT

redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True
)


def set_json(key: str, value: dict, ttl_seconds: int = 1800):
    redis_client.setex(
        key,
        ttl_seconds,
        json.dumps(value)
    )


def get_json(key: str):
    value = redis_client.get(key)

    if not value:
        return None

    return json.loads(value)


def delete_key(key: str):
    redis_client.delete(key)