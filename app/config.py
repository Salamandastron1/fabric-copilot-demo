from typing import Literal
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    ENV: Literal["dev", "test", "prod"] = "dev"

    # Fabric / Azure
    FABRIC_ONELAKE_ACCOUNT_URL: str
    FABRIC_SQL_SERVER: str
    FABRIC_SQL_DATABASE: str

    # Managed Identity Client ID (optional, for User-Assigned MI)
    AZURE_CLIENT_ID: str | None = None

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)


settings = Settings()
