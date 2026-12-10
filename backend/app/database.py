from motor.motor_asyncio import AsyncIOMotorClient
from .config import settings

client = AsyncIOMotorClient(settings.mongodb_uri)
db = client[settings.db_name]

submissions = db["submissions"]
sessions = db["viva_sessions"]
# Add this at the bottom
tests = db["tests"]