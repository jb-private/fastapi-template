from datetime import datetime
from uuid import UUID

from fastapi import APIRouter, status
from pydantic import BaseModel, Field

from app.dependencies import ExampleRepositoryDep
from app.domains.example.application.commands import CreateExampleCommand
from app.domains.example.application.use_cases import CreateExample, GetExample
from app.domains.example.domain.model import Example

router = APIRouter(prefix="/api/v1/examples", tags=["examples"])


class CreateExampleRequest(BaseModel):
    name: str = Field(min_length=1, max_length=200)


class ExampleResponse(BaseModel):
    id: UUID
    name: str
    created_at: datetime

    @classmethod
    def from_domain(cls, example: Example) -> "ExampleResponse":
        return cls(id=example.id, name=example.name, created_at=example.created_at)


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_example(
    body: CreateExampleRequest, repository: ExampleRepositoryDep
) -> ExampleResponse:
    return ExampleResponse.from_domain(
        await CreateExample(repository).execute(CreateExampleCommand(body.name))
    )


@router.get("/{example_id}")
async def get_example(example_id: UUID, repository: ExampleRepositoryDep) -> ExampleResponse:
    return ExampleResponse.from_domain(await GetExample(repository).execute(example_id))
