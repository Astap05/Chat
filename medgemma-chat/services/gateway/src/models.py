from pydantic import BaseModel


class ChatMessage(BaseModel):
    owner: str
    caption: str | None
    images: list[str] | None
