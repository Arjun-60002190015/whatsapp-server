# database.py

from beanie import init_beanie
from pymongo import AsyncMongoClient

from datamodels.models import Conversation, Message, User


async def initialize_database(
    mongo_uri: str,
    database_name: str,
) -> AsyncMongoClient:
    client = AsyncMongoClient(mongo_uri)

    await init_beanie(
        database=client[database_name],
        document_models=[
            User,
            Conversation,
            Message,
        ],
    )

    return client