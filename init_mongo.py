import os
from dotenv import load_dotenv

load_dotenv()  # <-- THIS LINE LOADS .env

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")




from pymongo import MongoClient

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
articles_col = db["articles"]

print("Connected to DB:", db.name)
print("Collection:", articles_col.name)

