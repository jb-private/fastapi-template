from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import UUID, uuid4

from .errors import InvalidExampleName


@dataclass(frozen=True, slots=True)
class Example:
    id: UUID
    name: str
    created_at: datetime

    @classmethod
    def create(cls, name: str) -> "Example":
        normalized = name.strip()
        if not normalized:
            raise InvalidExampleName("name is required")
        return cls(id=uuid4(), name=normalized, created_at=datetime.now(UTC))
