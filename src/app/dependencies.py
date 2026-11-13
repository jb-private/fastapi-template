from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.domains.example.domain.repository import ExampleRepository
from app.domains.example.infrastructure.persistence.repository import SqlAlchemyExampleRepository


def get_example_repository(
    session: Annotated[AsyncSession, Depends(get_session)],
) -> ExampleRepository:
    return SqlAlchemyExampleRepository(session)


ExampleRepositoryDep = Annotated[ExampleRepository, Depends(get_example_repository)]
