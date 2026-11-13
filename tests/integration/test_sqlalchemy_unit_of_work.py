import pytest
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from app.domains.example.domain.model import Example
from app.domains.example.infrastructure.persistence.base import Base
from app.domains.example.infrastructure.persistence.repository import SqlAlchemyExampleRepository
from app.domains.example.infrastructure.persistence.unit_of_work import SqlAlchemyUnitOfWork


@pytest.mark.asyncio
async def test_unit_of_work_commits_repository_changes() -> None:
    engine = create_async_engine("sqlite+aiosqlite:///:memory:")
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(engine, expire_on_commit=False)
    example = Example.create("first")

    async with SqlAlchemyUnitOfWork(factory) as unit_of_work:
        await SqlAlchemyExampleRepository(unit_of_work.session).add(example)
        await unit_of_work.commit()

    async with factory() as session:
        assert await SqlAlchemyExampleRepository(session).get(example.id) == example
    await engine.dispose()
