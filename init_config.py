from pymongo import MongoClient
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()
client = MongoClient(os.getenv("MONGO_URI"))
db = client[os.getenv("DB_NAME")]

db.settings.update_one(
    {"_id": "config"},
    {"$setOnInsert": {
        "paused": False,
        "updated_at": datetime.utcnow()
    }},
    upsert=True
)

print("Config initialized")

