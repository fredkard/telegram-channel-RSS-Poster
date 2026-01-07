import os
import feedparser
import trafilatura
from datetime import datetime
from pymongo import MongoClient
from dotenv import load_dotenv

# =========================
# ENV
# =========================
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

if not MONGO_URI or not DB_NAME:
    raise RuntimeError("Missing MongoDB configuration")

# =========================
# DB
# =========================
client = MongoClient(MONGO_URI)
db = client[DB_NAME]

articles_col = db["articles"]
blacklist_col = db["blacklist"]

# =========================
# RSS FEEDS
# =========================
RSS_FEEDS = [
    "https://feeds.feedburner.com/TheHackersNews",
    "https://www.bleepingcomputer.com/feed/",
    "https://krebsonsecurity.com/feed/",
]

# =========================
# HELPERS
# =========================

def get_blacklist_keywords():
    keywords = []
    for doc in blacklist_col.find():
        kw = doc.get("keyword")
        if isinstance(kw, str) and kw.strip():
            keywords.append(kw.lower())
    return keywords



def extract_full_text(url):
    try:
        downloaded = trafilatura.fetch_url(url)
        if not downloaded:
            return ""
        text = trafilatura.extract(downloaded)
        return text or ""
    except Exception as e:
        print("[Extractor error]", e)
        return ""




def is_blacklisted(text, blacklist):
    text = text.lower()
    return any(word in text for word in blacklist)

# =========================
# MAIN
# =========================
def main():
    blacklist = get_blacklist_keywords()
    new_count = 0

    for feed_url in RSS_FEEDS:
        print(f"[RSS] Fetching: {feed_url}")
        feed = feedparser.parse(feed_url)

        for entry in feed.entries:
            url = entry.get("link")
            title = entry.get("title", "").strip()

            if not url or not title:
                continue

            # Duplicate check
            if articles_col.find_one({"url": url}):
                continue

            print("→ New article:", title)

            # Fetch full content
            content = extract_full_text(url)
            print("  Content length:", len(content))

            # Skip empty extraction
            if len(content) < 300:
                print("  ⚠ Skipped (content too short)")
                continue

            # Blacklist filter
            if is_blacklisted(f"{title} {content}", blacklist):
                print("  🚫 Skipped (blacklisted)")
                continue

            doc = {
                "title": title,
                "url": url,
                "content": content,
                "posted": False,
                "created_at": datetime.utcnow()
            }

            articles_col.insert_one(doc)
            new_count += 1

    print(f"\n[Rss] {new_count} new articles saved")


# =========================
# ENTRY
# =========================
if __name__ == "__main__":
    main()
