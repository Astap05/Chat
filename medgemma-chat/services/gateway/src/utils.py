from typing import Any

from models import ChatMessage


def form_medgema_assistant_msg(caption: str) -> dict[str, Any]:
    return {
        "role": "assistant",
        "content": [{"type": "text", "text": caption}],
    }


def form_medgema_user_msg(
    caption: str | None,
    image_urls: list[str] | None,
) -> dict[str, Any]:
    content = []

    if caption:
        content.append({"type": "text", "text": caption})

    if image_urls:
        for url in image_urls:
            content.append({"type": "image", "image": url})

    return {
        "role": "user",
        "content": content,
    }


def form_client_message(message: dict[str, Any]) -> ChatMessage | None:
    owner: str = message["role"]
    caption: str | None = None
    images: list[str] | None = None

    for part in message["content"]:
        match part["type"]:
            case "text":
                caption = part["text"]
            case "image":
                if not images:
                    images = []
                images.append(part["image"])
            case _:
                pass

    if caption or images:
        return ChatMessage(owner=owner, caption=caption, images=images)


def form_client_messages(messages: list[dict[str, Any]]) -> list[ChatMessage]:
    result = []

    for message in messages:
        client_msg = form_client_message(message)
        if client_msg:  # Only add non-None messages
            result.append(client_msg)

    return result
