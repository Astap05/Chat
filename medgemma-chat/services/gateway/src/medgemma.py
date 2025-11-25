# Medgemma service client

from typing import Any

import httpx
import logging

from settings import settings

logger = logging.getLogger(__name__)

BASE_URL = settings.medgemma_addr


async def process(message: list[dict[str, Any]]) -> str:
    async with httpx.AsyncClient() as client:
        try:
            logger.info(f"Sending request to medgemma at {BASE_URL}/")
            response = await client.post(
                f"{BASE_URL}/",
                json=message,
                timeout=None,
            )
            response.raise_for_status()
            # Medgemma returns a plain string, not JSON
            result = response.text
            logger.info(f"Received response from medgemma: {result[:100] if result else 'None'}...")
            return result
        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP error from medgemma: {e.response.status_code} - {e.response.text}")
            raise
        except httpx.RequestError as e:
            logger.error(f"Request error to medgemma: {e}")
            raise
