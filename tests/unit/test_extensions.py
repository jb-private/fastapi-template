import pytest

from app.core.config import Settings
from app.extensions.registry import AdapterRegistry, validate_extensions


def test_enabled_extension_requires_adapter() -> None:
    settings = Settings(redis_enabled=True)
    with pytest.raises(RuntimeError, match="redis"):
        validate_extensions(settings, AdapterRegistry())
