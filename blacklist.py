import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()
client = MongoClient(os.getenv("MONGO_URI"))
db = client[os.getenv("DB_NAME")]

def get_blacklist():
    doc = db.settings.find_one({"_id": "blacklist"})
    return [k.lower() for k in doc.get("keywords", [])] if doc else []

def is_blacklisted(text, keywords):
    text = text.lower()
    return any(k in text for k in keywords)

