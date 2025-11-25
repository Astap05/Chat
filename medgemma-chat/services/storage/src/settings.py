from pathlib import Path
from typing import Annotated
import os

from pydantic_settings import BaseSettings
from pydantic import Field, AfterValidator


def validate_directory(value: str) -> Path:
    path = Path(value)

    if not path.exists():
        os.makedirs(path, exist_ok=True)

    if not os.access(path, os.R_OK | os.W_OK):
        raise ValueError(f"Insufficient permissions for directory: {value}")

    return path.resolve()


class Settings(BaseSettings):
    history_storage_dir: Annotated[Path, AfterValidator(validate_directory)] = Field(
        alias="HISTORY_STORAGE_DIR"
    )
    assets_storage_dir: Annotated[Path, AfterValidator(validate_directory)] = Field(
        alias="ASSETS_STORAGE_DIR"
    )

    host: str = Field(alias="HOST", default="127.0.0.1")
    port: int = Field(alias="PORT", default=8000)

    context_length: int = Field(alias="CONTEXT_LENGTH", default=20)

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
