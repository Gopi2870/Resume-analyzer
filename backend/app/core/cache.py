import json
import os
from typing import Any


class CacheClient:
    """Redis-backed cache with automatic in-memory fallback."""

    def __init__(self) -> None:
        self._memory: dict[str, str] = {}
        self._redis = None
        redis_url = os.getenv("REDIS_URL")
        if redis_url:
            try:
                import redis
                self._redis = redis.from_url(redis_url, decode_responses=True)
            except Exception:
                self._redis = None

    def get_json(self, key: str) -> Any | None:
        raw = self._redis.get(key) if self._redis else self._memory.get(key)
        return json.loads(raw) if raw else None

    def set_json(self, key: str, value: Any, ttl_seconds: int = 300) -> None:
        raw = json.dumps(value)
        if self._redis:
            self._redis.setex(key, ttl_seconds, raw)
        else:
            self._memory[key] = raw
