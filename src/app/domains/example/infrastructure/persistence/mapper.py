from datetime import UTC

from ...domain.model import Example
from .model import ExampleRow


def to_row(example: Example) -> ExampleRow:
    return ExampleRow(id=example.id, name=example.name, created_at=example.created_at)


def to_domain(row: ExampleRow) -> Example:
    created_at = row.created_at if row.created_at.tzinfo else row.created_at.replace(tzinfo=UTC)
    return Example(id=row.id, name=row.name, created_at=created_at)
