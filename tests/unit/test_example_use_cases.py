from uuid import UUID

import pytest

from app.domains.example.application.commands import CreateExampleCommand
from app.domains.example.application.use_cases import CreateExample, GetExample
from app.domains.example.domain.errors import ExampleNotFound, InvalidExampleName
from app.domains.example.infrastructure.memory_repository import MemoryExampleRepository


@pytest.mark.asyncio
async def test_create_and_get_example() -> None:
    repository = MemoryExampleRepository()
    created = await CreateExample(repository).execute(CreateExampleCommand(name="  first  "))

    assert isinstance(created.id, UUID)
    assert created.name == "first"
    assert await GetExample(repository).execute(created.id) == created


@pytest.mark.asyncio
async def test_create_rejects_blank_name() -> None:
    with pytest.raises(InvalidExampleName):
        await CreateExample(MemoryExampleRepository()).execute(CreateExampleCommand(name="  "))


@pytest.mark.asyncio
async def test_get_reports_missing_example() -> None:
    with pytest.raises(ExampleNotFound):
        await GetExample(MemoryExampleRepository()).execute(UUID(int=0))
