from collections.abc import AsyncIterator
from typing import Any, Protocol


class TokenProvider(Protocol):
    async def issue(self, subject: str, claims: dict[str, Any]) -> str: ...
    async def verify(self, token: str) -> dict[str, Any]: ...


class Cache(Protocol):
    async def get(self, key: str) -> bytes | None: ...
    async def set(self, key: str, value: bytes, ttl_seconds: int) -> None: ...


class EventPublisher(Protocol):
    async def publish(self, topic: str, payload: bytes) -> None: ...


class ObjectStorage(Protocol):
    async def put(self, key: str, content: AsyncIterator[bytes]) -> None: ...


class Metrics(Protocol):
    def increment(self, name: str, tags: dict[str, str]) -> None: ...
