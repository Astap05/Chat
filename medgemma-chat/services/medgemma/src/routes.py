from typing import Any
import logging

from fastapi import APIRouter
from fastapi import HTTPException

from core import process

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/")
async def process_message(message: list[dict[str, Any]]) -> str:
    try:
        logger.info(f"Received message request with {len(message)} messages")
        logger.debug(f"Message content: {message}")
        
        logger.info("Processing message with medgemma model (this may take a while)...")
        result = process(message)
        logger.info("Model processing completed")
        # Pipeline returns list of results, each result is a dict with "generated_text"
        # generated_text is a list of messages
        if not result or not result[0] or not result[0][0]:
            raise ValueError("Empty response from model")
        
        generated_text = result[0][0]["generated_text"]
        
        # generated_text is a list of message dicts
        # We need the last message which should be the assistant's response
        if not generated_text:
            raise ValueError("No generated text in response")
        
        last_message = generated_text[-1]
        
        # Extract text content from the message
        if isinstance(last_message.get("content"), list):
            # If content is a list, extract text from it
            text_content = None
            for item in last_message["content"]:
                if isinstance(item, dict) and item.get("type") == "text":
                    text_content = item.get("text")
                    break
            if text_content:
                return text_content
        elif isinstance(last_message.get("content"), str):
            # If content is a string, return it directly
            return last_message["content"]
        
        # Fallback: try to get any text from the message
        if "content" in last_message:
            return str(last_message["content"])
        
        raise ValueError("Could not extract text from model response")
    except Exception as e:
        import traceback
        error_detail = f"Error processing message: {str(e)}\n{traceback.format_exc()}"
        raise HTTPException(status_code=500, detail=error_detail)
