from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from ...domain.model import Example
from .mapper import to_domain, to_row
from .model import ExampleRow


class SqlAlchemyExampleRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add(self, example: Example) -> Example:
        self._session.add(to_row(example))
        await self._session.flush()
        return example

    async def get(self, example_id: UUID) -> Example | None:
        row = await self._session.get(ExampleRow, example_id)
        return to_domain(row) if row else None
