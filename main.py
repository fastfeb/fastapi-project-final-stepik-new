from models.books import BooksModel
from database import engine, Base
from contextlib import asynccontextmanager
from fastapi import FastAPI, APIRouter
from routers.books import router as router_books


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    pass


app = FastAPI(lifespan=lifespan)

app.include_router(router_books)

