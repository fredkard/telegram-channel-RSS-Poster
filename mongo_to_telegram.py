import os
import asyncio
from dotenv import load_dotenv
from pymongo import MongoClient
from telegram import Bot

load_dotenv()

TG_BOT_TOKEN = os.getenv("TG_BOT_TOKEN")
TG_CHANNEL_ID = os.getenv("TG_CHANNEL_ID")
MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
articles = db["articles"]

article = articles.find_one({"posted": {"$ne": True}})

message = f"{article['title']}\n\n{article['url']}"

async def main():
    bot = Bot(token=TG_BOT_TOKEN)
    await bot.send_message(
        chat_id=TG_CHANNEL_ID,
        text=message,
        disable_web_page_preview=False
    )

    articles.update_one(
        {"_id": article["_id"]},
        {"$set": {"posted": True}}
    )

if __name__ == "__main__":
    asyncio.run(main())

