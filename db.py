import os
from dotenv import load_dotenv
import motor.motor_asyncio

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "voice_bot")

client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
db = client[MONGO_DB_NAME]


async def get_user_config(user_id: int):
    return await db.user_configs.find_one({"user_id": user_id})


async def update_user_config(user_id: int, updates: dict):
    await db.user_configs.update_one(
        {"user_id": user_id},
        {"$set": updates},
        upsert=True
    )


async def clear_user_config(user_id: int):
    await db.user_configs.delete_one({"user_id": user_id})
