from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="DB_", hide_input_in_errors=True)

    name: str = Field(min_length=1)
    user: str = Field(min_length=1)
    port: int = Field(ge=1, le=65535)
    drivename: str = "postgresql+psycopg"
    password: SecretStr = Field(min_length=1)
