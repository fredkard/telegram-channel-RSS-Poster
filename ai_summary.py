import os
import requests

API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
HEADERS = {"Authorization": f"Bearer {os.getenv('HF_API_TOKEN')}"}

def summarize(title, content):
    text = f"{title}. {content}"[:4000]

    payload = {
        "inputs": text,
        "parameters": {
            "max_length": 90,
            "min_length": 40,
            "do_sample": False
        }
    }

    try:
        r = requests.post(API_URL, headers=HEADERS, json=payload, timeout=30)
        if r.status_code != 200:
            return content[:300] + "..."
        return r.json()[0]["summary_text"]
    except Exception:
        return content[:300] + "..."

