from contextlib import asynccontextmanager

from fastapi import FastAPI

from SERVER.api.routes import routes as dbRouter
from SERVER.persistence.database import init_db, close_db
import SERVER.persistence.models
from SHARED.config import settings
from SERVER.memory.mem0 import Mem0Client


@asynccontextmanager
async def lifespan(app: FastAPI):

    await init_db()
    app.state.mem0 = Mem0Client(settings.mem0_url)

    yield 

    await app.state.mem0.close()
    await close_db()


def create_app() -> FastAPI:
    app = FastAPI(
        title="JARVIS API",
        version="1.0.0",
        lifespan=lifespan 
    )

    @app.get("/")
    async def root():
        return{
            "name": "JARVIS",
            "status":"online"
        }
    
    @app.get("/health")
    async def health():
        return {
            "status": "healthy"
        }

    app.include_router(dbRouter)
    return app