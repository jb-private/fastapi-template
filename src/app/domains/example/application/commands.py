from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CreateExampleCommand:
    name: str
