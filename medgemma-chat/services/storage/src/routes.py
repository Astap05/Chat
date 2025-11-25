from typing import Any
from fastapi import APIRouter, File, HTTPException, Query, Response, UploadFile
import io

from settings import settings
from context import get_context, append_context_multiple, delete_context
from assets import load_asset, save_asset

router = APIRouter()


@router.get("/context/{key}", response_model=list[dict[str, Any]])
async def get_chat_context(key: str):
    try:
        history = get_context(key)

        if not history:
            return []

        if len(history) > settings.context_length:
            context = history[-settings.context_length :]
        else:
            context = history

        return context

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve context: {str(e)}",
        )


@router.get("/history/{key}", response_model=list[dict[str, Any]])
async def get_chat_message_history(key: str):
    try:
        history = get_context(key)

        if not history:
            return []

        return history

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve context: {str(e)}",
        )


@router.get("/asset/{asset_key}")
async def get_asset(asset_key: str):
    try:
        image = load_asset(asset_key)

        img_byte_arr = io.BytesIO()
        image.save(img_byte_arr, format="PNG")
        img_byte_arr.seek(0)

        return Response(
            content=img_byte_arr.getvalue(),
            media_type="image/png",
            headers={"Content-Disposition": f"inline; filename={asset_key}.png"},
        )

    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Asset not found")
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to load asset: {str(e)}",
        )


@router.post("/asset")
async def post_asset(
    user_key: str = Query(..., description="User identifier"),
    file: UploadFile = File(..., description="Image file to upload"),
):
    try:
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")

        image_data = await file.read()

        if len(image_data) == 0:
            raise HTTPException(status_code=400, detail="Empty file")

        asset_key = save_asset(user_key, image_data)

        return {
            "asset_key": asset_key,
            "message": "Asset uploaded successfully",
            "url": f"/asset/{asset_key}",
        }

    except HTTPException:
        raise
    except Exception as _:
        raise HTTPException(
            status_code=500,
            detail="Failed to upload asset",
        )


@router.put("/history/{key}/append")
async def append_chat_message_history(key: str, messages: list[dict[str, Any]]):
    append_context_multiple(key, messages)


@router.delete("/history/{key}")
async def delete_chat(key: str):
    if not delete_context(key):
        raise HTTPException(
            status_code=404,
            detail="context not found",
        )
