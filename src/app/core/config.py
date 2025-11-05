from enum import Enum
from functools import cached_property, lru_cache
from pathlib import Path

from pydantic import PostgresDsn, SecretStr, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    APP_NAME: str
    APP_DESCRIPTION: str | None
    APP_VERSION: str | None
    LICENSE_NAME: str | None
    CONTACT_NAME: str | None
    CONTACT_EMAIL: str | None
    TOTP_SECRET_KEY: str


class CryptSettings(BaseSettings):
    SECRET_KEY: SecretStr
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    REFRESH_TOKEN_EXPIRE_DAYS: int


class PostgresSettings(BaseSettings):
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_SERVER: str
    POSTGRES_PORT: int
    POSTGRES_DB: str
    DEBUQ_POSTGRESQL: bool

    @computed_field
    @cached_property
    def POSTGRES_URI(self) -> str:
        return str(
            PostgresDsn.build(
                scheme="postgresql+asyncpg",
                username=self.POSTGRES_USER,
                password=self.POSTGRES_PASSWORD,
                host=self.POSTGRES_SERVER,
                port=self.POSTGRES_PORT,
                path=self.POSTGRES_DB,
            )
        )


class TestPostgresSettings(BaseSettings):
    TEST_POSTGRES_DB: str

    @computed_field
    @cached_property
    def TEST_POSTGRES_URI(self) -> str:
        return str(
            PostgresDsn.build(
                scheme="postgresql+asyncpg",
                username=self.POSTGRES_USER,
                password=self.POSTGRES_PASSWORD,
                host=self.POSTGRES_SERVER,
                port=self.POSTGRES_PORT,
                path=self.TEST_POSTGRES_DB,
            )
        )

class RedisSettings(BaseSettings):
    REDIS_HOST: str
    REDIS_PORT: int

    @computed_field
    @cached_property
    def REDIS_URL(self) -> str:
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}"

class FirstUserSettings(BaseSettings):
    ADMIN_NAME: str
    ADMIN_EMAIL: str
    ADMIN_PHONE: str
    ADMIN_PASSWORD: str


class EnvironmentOption(Enum):
    LOCAL = "local"
    PRODUCTION = "production"


class EnvironmentSettings(BaseSettings):
    ENVIRONMENT: EnvironmentOption


class Settings(
    AppSettings,
    PostgresSettings,
    FirstUserSettings,
    EnvironmentSettings,
    TestPostgresSettings,
    CryptSettings,
    RedisSettings,
):
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent.parent

    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env")


@lru_cache
def get_settings():
    return Settings()


settings = get_settings()
