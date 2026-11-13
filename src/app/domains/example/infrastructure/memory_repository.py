from uuid import UUID

from ..domain.model import Example


class MemoryExampleRepository:
    def __init__(self) -> None:
        self._items: dict[UUID, Example] = {}

    async def add(self, example: Example) -> Example:
        self._items[example.id] = example
        return example

    async def get(self, example_id: UUID) -> Example | None:
        return self._items.get(example_id)
