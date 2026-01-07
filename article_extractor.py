import trafilatura

def extract_full_text(url):
    try:
        downloaded = trafilatura.fetch_url(url)
        if not downloaded:
            return ""
        text = trafilatura.extract(downloaded)
        return text or ""
    except Exception as e:
        print("Extractor error:", e)
        return ""
