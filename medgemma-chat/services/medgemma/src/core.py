from typing import Any
import logging

from huggingface_hub import login
from transformers import pipeline

from settings import settings

logger = logging.getLogger(__name__)

device = "cpu" if settings.use_cpu else None

logger.info("Logging into Hugging Face...")
login(token=settings.hugging_face_token, new_session=False)
logger.info("Loading medgemma model (this may take a while on first run)...")
__pipe = pipeline("image-text-to-text", model="google/medgemma-4b-it", device=device)
logger.info("Model loaded successfully")


def _validate_and_fix_messages(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """
    Validates and fixes message format to ensure proper role alternation.
    Medgemma requires: user/assistant/user/assistant/...
    """
    if not messages:
        raise ValueError("Messages list cannot be empty")
    
    # Filter out empty messages
    messages = [msg for msg in messages if msg.get("content")]
    
    if not messages:
        raise ValueError("No valid messages found")
    
    # Remove consecutive duplicate roles
    fixed_messages = []
    last_role = None
    
    for msg in messages:
        current_role = msg.get("role")
        
        # Skip if same role as previous (except for first message)
        if last_role and current_role == last_role:
            continue
        
        fixed_messages.append(msg)
        last_role = current_role
    
    # Ensure first message is user
    if fixed_messages and fixed_messages[0].get("role") != "user":
        # If first message is not user, skip it (shouldn't happen in normal flow)
        fixed_messages = fixed_messages[1:] if len(fixed_messages) > 1 else fixed_messages
    
    if not fixed_messages:
        raise ValueError("No valid messages after validation")
    
    return fixed_messages


def process(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    # Validate and fix message format
    logger.info(f"Validating {len(messages)} messages...")
    validated_messages = _validate_and_fix_messages(messages)
    logger.info(f"After validation: {len(validated_messages)} messages")
    logger.info("Running model pipeline (this may take 30-60 seconds or more)...")
    result = __pipe([validated_messages])
    logger.info("Model pipeline completed")
    return result
