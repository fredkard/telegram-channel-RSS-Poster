import os
from dotenv import load_dotenv

load_dotenv()  # <-- THIS LINE LOADS .env


import feedparser
from pymongo import MongoClient, errors
from datetime import datetime

import os
from dotenv import load_dotenv
from pymongo import MongoClient

# 1️⃣ Load .env
load_dotenv()

# 2️⃣ Read env variables
MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

if not MONGO_URI or not DB_NAME:
    raise RuntimeError("MONGO_URI or DB_NAME not loaded")

print("Mongo URI:", MONGO_URI)
print("DB NAME:", DB_NAME)

# 3️⃣ Connect to MongoDB
client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# 4️⃣ Define collection
articles_col = db["articles"]

# 5️⃣ NOW you can print it
print("Articles collection:", articles_col.name)



RSS_FEEDS = {
    "TechCrunch": "https://techcrunch.com/feed/",
    "The Verge": "https://www.theverge.com/rss/index.xml",
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
    "Medium Programming": "https://medium.com/feed/tag/programming",
    "Medium DevOps": "https://medium.com/feed/tag/devops",
}

def run():
    count = 0
    for source, url in RSS_FEEDS.items():
        feed = feedparser.parse(url)
        for e in feed.entries:
            try:
                articles_col.insert_one({
                    "title": e.get("title", ""),
                    "url": e.get("link"),
                    "summary": e.get("summary", "")[:1500],
                    "source": source,
                    "posted": False,
                    "created_at": datetime.utcnow()
                })
                count += 1
            except errors.DuplicateKeyError:
                pass
    print(f"[RSS] {count} new articles")

if __name__ == "__main__":
    run()

