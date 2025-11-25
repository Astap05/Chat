# Storage service client

from typing import Any

from fastapi import UploadFile
import httpx

from settings import settings


BASE_URL = settings.storage_addr


async def get_chat_context(key: str) -> list[dict[str, Any]]:
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/context/{key}")
        response.raise_for_status()
        return response.json()


async def get_chat_history(key: str) -> list[dict[str, Any]]:
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/history/{key}")
        response.raise_for_status()
        return response.json()


async def get_asset(asset_key: str) -> Any:
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/asset/{asset_key}")
        response.raise_for_status()
        return response.json()


def get_asset_url(asset_key: str) -> str:
    return f"{BASE_URL}/asset/{asset_key}"


async def post_asset(user_key: str, file: UploadFile) -> dict[str, str]:
    async with httpx.AsyncClient() as client:
        file_content = await file.read()
        files = {"file": (file.filename, file_content, file.content_type)}

        response = await client.post(
            f"{BASE_URL}/asset", params={"user_key": user_key}, files=files
        )
        response.raise_for_status()
        return response.json()


async def append_chat_history(key: str, messages: list[dict[str, Any]]) -> Any:
    async with httpx.AsyncClient() as client:
        response = await client.put(
            f"{BASE_URL}/history/{key}/append",
            json=messages,
        )
        response.raise_for_status()
        return response.json()


async def delete_chat(key: str) -> Any:
    async with httpx.AsyncClient() as client:
        response = await client.delete(f"{BASE_URL}/history/{key}")
        response.raise_for_status()
        return response.json()
