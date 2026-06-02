from motor.motor_asyncio import AsyncIOMotorClient
from .config import settings

client: AsyncIOMotorClient | None = None

async def connect_to_mongo():
    global client
    client = AsyncIOMotorClient(settings.MONGODB_URI)
    return client

async def close_mongo_connection():
    global client
    if client:
        client.close()

def get_db():
    from .config import settings
    if not client:
        raise RuntimeError("Mongo client not initialized")
    return client[settings.MONGODB_DB]
