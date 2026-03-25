import motor.motor_asyncio
from pymongo.server_api import ServerApi
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
DATABASE_NAME = "lumiskin_db"

client = motor.motor_asyncio.AsyncIOMotorClient(
    MONGO_URL,
    server_api=ServerApi('1')
)

database = client[DATABASE_NAME]

users_collection = database.get_collection("users")

async def ping_db():
    try:
        await client.admin.command('ping')
        print("✅ Successfully connected to MongoDB!")
    except Exception as e:
        print(f"❌ MongoDB connection failed: {e}")
