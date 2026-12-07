# main.py

from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.routes.session import router as session_router
from config import SETTINGS
from db.mongo import initialize_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    mongo_client = await initialize_database(
        mongo_uri=SETTINGS.MONGODB_URI,
        database_name=SETTINGS.MONGODB_DATABASE,
    )

    app.state.mongo_client = mongo_client

    yield

    await mongo_client.close()


app = FastAPI(
    title="WhatsApp Learning Clone",
    lifespan=lifespan,
)

app.include_router(session_router)
