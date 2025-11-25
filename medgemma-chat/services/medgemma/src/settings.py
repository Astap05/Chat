from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    use_cpu: bool = Field(alias="USE_CPU", default=False)
    workers_count: int = Field(alias="WORKERS_COUNT", default=1)

    host: str = Field(alias="HOST", default="127.0.0.1")
    port: int = Field(alias="PORT", default=8000)

    hugging_face_token: str = Field(alias="HUGGING_FACE_TOKEN")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
