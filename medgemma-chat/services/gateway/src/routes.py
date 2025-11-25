import uuid

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile, Response
from fastapi.responses import RedirectResponse
import httpx

from models import ChatMessage
from utils import (
    form_client_message,
    form_medgema_assistant_msg,
    form_client_messages,
    form_medgema_user_msg,
)
from settings import settings

import storage
import medgemma

router = APIRouter()


def create_key(response: Response) -> str:
    key = str(uuid.uuid4())
    response.set_cookie(
        key="session",
        value=key,
        max_age=30 * 24 * 60 * 60,
        httponly=True,
        secure=True,
        samesite="none",
    )
    return key


@router.get("/")
async def redirect_to_client():
    raise HTTPException(
        status_code=307,
        detail="Temporary Redirect",
        headers={"Location": settings.client_addr}
    )


@router.get("/history")
async def get_chat_history(
    request: Request,
    response: Response,
) -> list[ChatMessage]:
    key = request.cookies.get("session")
    if not key:
        key = create_key(response)

    r = await storage.get_chat_history(key)
    return form_client_messages(r)


@router.post("/message")
async def post_message(
    request: Request,
    response: Response,
    message: str = Form(None),
    images: list[UploadFile] = File(None),
) -> ChatMessage | None:
    import logging
    logger = logging.getLogger(__name__)
    
    try:
        key = request.cookies.get("session")
        if not key:
            key = create_key(response)

        logger.info(f"Processing message for session {key}")
        
        context = await storage.get_chat_context(key)
        logger.info(f"Retrieved context: {len(context)} messages")
        
        asset_urls: list[str] = []

        if images:
            for image in images:
                try:
                    asset_r = await storage.post_asset(key, image)
                    asset_key = asset_r["asset_key"]
                    if asset_key:
                        asset_urls.append(f"{settings.addr}/asset/{asset_key}")
                except Exception as e:
                    logger.error(f"Error uploading asset: {e}")

        llm_request = form_medgema_user_msg(message, asset_urls if asset_urls else None)
        context.append(llm_request)
        
        logger.info(f"Sending {len(context)} messages to medgemma")
        logger.debug(f"Context: {context}")
        
        llm_response_text = await medgemma.process(context)
        logger.info(f"Received response from medgemma: {llm_response_text[:100] if llm_response_text else 'None'}...")
        
        if not llm_response_text:
            raise ValueError("Empty response from medgemma")
        
        llm_response = form_medgema_assistant_msg(llm_response_text)

        await storage.append_chat_history(key, [llm_request, llm_response])

        client_message = form_client_message(llm_response)
        if not client_message:
            raise ValueError("Failed to form client message from medgemma response")
        
        return client_message
        
    except httpx.HTTPStatusError as e:
        logger.error(f"HTTP error from medgemma: {e.response.status_code} - {e.response.text}")
        raise HTTPException(
            status_code=502,
            detail=f"Medgemma service error: {e.response.status_code}"
        )
    except httpx.RequestError as e:
        logger.error(f"Request error to medgemma: {e}")
        raise HTTPException(
            status_code=502,
            detail="Medgemma service unavailable"
        )
    except Exception as e:
        logger.error(f"Error processing message: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/asset/{asset_key}")
async def get_asset(asset_key: str):
    try:
        storage_url = storage.get_asset_url(asset_key)

        async with httpx.AsyncClient() as client:
            response = await client.get(storage_url)
            response.raise_for_status()

            content_type = response.headers.get(
                "content-type", "application/octet-stream"
            )

            return Response(
                content=response.content,
                media_type=content_type,
                headers={
                    "Content-Length": str(len(response.content)),
                    "Cache-Control": "public, max-age=3600",
                    "Access-Control-Allow-Origin": "*",
                },
            )

    except httpx.HTTPStatusError as e:
        raise HTTPException(
            status_code=e.response.status_code, detail="Asset not found"
        )
    except httpx.RequestError:
        raise HTTPException(status_code=502, detail="Storage service unavailable")
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")
