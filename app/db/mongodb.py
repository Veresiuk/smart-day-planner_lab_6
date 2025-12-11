from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings
from app.core.logger import logger

client = AsyncIOMotorClient(settings.MONGO_URI)
db = client.smart_day_planner

# Ensure indices could be created here (omitted for brevity)
logger.debug("Connected to MongoDB")
