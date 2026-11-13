from typing import Protocol
from uuid import UUID

from .model import Example


class ExampleRepository(Protocol):
    async def add(self, example: Example) -> Example: ...
    async def get(self, example_id: UUID) -> Example | None: ...
