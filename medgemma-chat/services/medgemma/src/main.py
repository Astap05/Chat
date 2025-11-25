from fastapi import FastAPI
import uvicorn
import logging

from routes import router
from settings import settings
from core import process

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

app = FastAPI(title="Medgemma service", description="Service responsible for llm stuff")
app.include_router(router)


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        workers=settings.workers_count,
        log_level="info",
    )
