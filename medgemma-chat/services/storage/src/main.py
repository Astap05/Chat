from fastapi import FastAPI
import uvicorn

from routes import router
from settings import settings


app = FastAPI(
    title="Storage service", description="Chat history & assets storage http server"
)
app.include_router(router)


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
    )
