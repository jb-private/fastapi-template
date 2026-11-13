from dataclasses import dataclass

from app.core.config import Settings


@dataclass(frozen=True)
class AdapterRegistry:
    jwt: bool = False
    redis: bool = False
    kafka: bool = False
    grpc: bool = False
    aws: bool = False
    gcp: bool = False


def validate_extensions(settings: Settings, adapters: AdapterRegistry) -> None:
    enabled = {
        "jwt": settings.jwt_enabled,
        "redis": settings.redis_enabled,
        "kafka": settings.kafka_enabled,
        "grpc": settings.grpc_enabled,
        "aws": settings.cloud_provider == "aws",
        "gcp": settings.cloud_provider == "gcp",
    }
    for name, active in enabled.items():
        if active and not getattr(adapters, name):
            raise RuntimeError(f"feature {name} is enabled but no adapter is registered")
