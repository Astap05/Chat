from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    host: str = Field(alias="HOST", default="127.0.0.1")
    port: int = Field(alias="PORT", default=8000)
    addr: str = Field(alias="ADDR", default="http://127.0.0.1:8000")

    medgemma_addr: str = Field(alias="MEDGEMMA_SERVICE_ADDR")
    storage_addr: str = Field(alias="STORAGE_SERVICE_ADDR")
    client_addr: str = Field(alias="CLIENT_ADDR")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
