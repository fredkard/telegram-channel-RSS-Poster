from pymongo import MongoClient
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()
client = MongoClient(os.getenv("MONGO_URI"))
db = client[os.getenv("DB_NAME")]

db.settings.update_one(
    {"_id": "blacklist"},
    {"$setOnInsert": {
        "keywords": ["crypto", "airdrop", "giveaway", "job", "hiring"],
        "updated_at": datetime.utcnow()
    }},
    upsert=True
)

print("Blacklist initialized")

