from fastapi import FastAPI
from routers.books import router as books_router
from contextlib import asynccontextmanager
from database import engine, Model

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)

    print("База данных готова к работе")

    yield

    print("Выключение сервера")

app = FastAPI(lifespan=lifespan)
app.include_router(books_router)