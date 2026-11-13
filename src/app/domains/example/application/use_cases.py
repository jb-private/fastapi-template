from uuid import UUID

from ..domain.errors import ExampleNotFound
from ..domain.model import Example
from ..domain.repository import ExampleRepository
from .commands import CreateExampleCommand


class CreateExample:
    def __init__(self, repository: ExampleRepository) -> None:
        self._repository = repository

    async def execute(self, command: CreateExampleCommand) -> Example:
        return await self._repository.add(Example.create(command.name))


class GetExample:
    def __init__(self, repository: ExampleRepository) -> None:
        self._repository = repository

    async def execute(self, example_id: UUID) -> Example:
        example = await self._repository.get(example_id)
        if example is None:
            raise ExampleNotFound(str(example_id))
        return example
