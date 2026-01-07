import os
import asyncio
import html
from dotenv import load_dotenv
from pymongo import MongoClient
from telegram import Bot

from ai_summary import summarize

# =========================
# ENV
# =========================
load_dotenv()

TG_BOT_TOKEN = os.getenv("TG_BOT_POSTER_TOKEN")
TG_CHANNEL_ID = os.getenv("TG_CHANNEL_ID")
MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

if not all([TG_BOT_TOKEN, TG_CHANNEL_ID, MONGO_URI, DB_NAME]):
    raise RuntimeError("Missing required environment variables")

# =========================
# DB
# =========================
client = MongoClient(MONGO_URI)
db = client[DB_NAME]
articles_col = db["articles"]

# =========================
# MAIN
# =========================
async def main():
    article = articles_col.find_one(
        {"posted": {"$ne": True}},
        sort=[("created_at", 1)]
    )

    if not article:
        print("ℹ No unposted articles available")
        return

    title = article.get("title", "").strip()
    content = article.get("content", "").strip()
    url = article.get("url", "").strip()

    print("📰 TITLE:", title)
    print("📄 CONTENT LENGTH:", len(content))

    # =========================
    # AI SUMMARY
    # =========================
    summary = None

    if len(content) > 300:
        summary = summarize(title, content)

    if not summary:
        print("⚠ AI summary unavailable, using fallback")
        summary = content[:350] + "..." if content else "Summary not available."

    print("🤖 FINAL SUMMARY:")
    print(summary)

    # =========================
    # TELEGRAM MESSAGE
    # =========================
    message = f"""
📰 <b>{html.escape(title)}</b>

🤖 <b>AI Summary</b>
{html.escape(summary)}

🔗 <a href="{html.escape(url)}">Read Article</a>
"""

    bot = Bot(token=TG_BOT_TOKEN)

    await bot.send_message(
        chat_id=TG_CHANNEL_ID,
        text=message,
        parse_mode="HTML",
        disable_web_page_preview=False
    )

    # =========================
    # UPDATE DB
    # =========================
    articles_col.update_one(
        {"_id": article["_id"]},
        {"$set": {"posted": True, "posted_at": __import__("datetime").datetime.utcnow()}}
    )

    print("✅ Article posted successfully")

# =========================
# ENTRY
# =========================
if __name__ == "__main__":
    asyncio.run(main())
