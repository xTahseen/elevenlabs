import os
from dotenv import load_dotenv
import motor.motor_asyncio

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

# MongoDB connection
client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
db = client["voice_bot"]
users_collection = db["users"]

# Function to get user config
async def get_user_config(user_id):
    user = await users_collection.find_one({"user_id": user_id})
    return user if user else None

# Function to update user config
async def update_user_config(user_id, config_data):
    await users_collection.update_one(
        {"user_id": user_id},
        {"$set": config_data},
        upsert=True
    )

# Function to clear user config
async def clear_user_config(user_id):
    await users_collection.update_one(
        {"user_id": user_id},
        {"$set": {"api_key": None, "voice_id": None, "voice_settings": {}}},
        upsert=True
    )
