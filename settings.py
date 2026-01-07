import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()
client = MongoClient(os.getenv("MONGO_URI"))
db = client[os.getenv("DB_NAME")]

def is_paused():
    doc = db.settings.find_one({"_id": "config"})
    return doc.get("paused", False)

