import os
from telegram.ext import ApplicationBuilder, CommandHandler
from telegram import Update
from pymongo import MongoClient
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS").split(",")]

client = MongoClient(os.getenv("MONGO_URI"))
db = client[os.getenv("DB_NAME")]

def admin_only(func):
    async def wrapper(update: Update, context):
        if update.effective_user.id not in ADMIN_IDS:
            return
        return await func(update, context)
    return wrapper

@admin_only
async def pause(update, context):
    db.settings.update_one({"_id": "config"}, {"$set": {"paused": True}})
    await update.message.reply_text("⏸ Paused")

@admin_only
async def resume(update, context):
    db.settings.update_one({"_id": "config"}, {"$set": {"paused": False}})
    await update.message.reply_text("▶️ Resumed")

@admin_only
async def blacklist(update, context):
    doc = db.settings.find_one({"_id": "blacklist"})
    await update.message.reply_text("\n".join(doc["keywords"]))

@admin_only
async def add(update, context):
    word = context.args[0].lower()
    db.settings.update_one(
        {"_id": "blacklist"},
        {"$addToSet": {"keywords": word}}
    )
    await update.message.reply_text(f"Added {word}")

def main():
    app = ApplicationBuilder().token(os.getenv("TG_BOT_TOKEN")).build()
    app.add_handler(CommandHandler("pause", pause))
    app.add_handler(CommandHandler("resume", resume))
    app.add_handler(CommandHandler("blacklist", blacklist))
    app.add_handler(CommandHandler("blacklist_add", add))
    app.run_polling()

if __name__ == "__main__":
    main()

