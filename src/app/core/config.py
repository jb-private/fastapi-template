from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    app_name: str = "fastapi-domain-template"
    environment: str = "local"
    database_url: str = "postgresql+asyncpg://app:app@localhost:5432/app"
    jwt_enabled: bool = False
    redis_enabled: bool = False
    kafka_enabled: bool = False
    grpc_enabled: bool = False
    cloud_provider: str = "none"


@lru_cache
def get_settings() -> Settings:
    return Settings()
