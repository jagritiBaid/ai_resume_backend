from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Resume Assistant"
    app_env: str = "development"
    debug: bool = False
    database_url: str  # required, no default → fails fast if missing
    jwt_secret_key: str  # required, no default → fails fast if missing
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()