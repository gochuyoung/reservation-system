from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="APP_")

    cors_origins: list[
        str
    ] = []  # env: APP_CORS_ORIGINS='["https://www.yogitribe.life"]'
    version: str = "dev"
    git_sha: str = "unknown"
