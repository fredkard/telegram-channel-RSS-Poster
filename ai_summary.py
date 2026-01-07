import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://router.huggingface.co/hf-inference/models/facebook/bart-large-cnn"

HF_API_TOKEN = os.getenv("HF_API_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {HF_API_TOKEN}",
    "Content-Type": "application/json"
}

def summarize(title, content):
    if not HF_API_TOKEN:
        print("[AI] HF_API_TOKEN missing")
        return None

    text = f"{title}. {content}".strip()[:2000]

    payload = {
        "inputs": text,
        "parameters": {
            "max_length": 90,
            "min_length": 40,
            "do_sample": False
        }
    }

    try:
        r = requests.post(API_URL, headers=HEADERS, json=payload, timeout=60)

        print("[AI] Status:", r.status_code)

        if r.status_code != 200:
            print("[AI] Error response:", r.text)
            return None

        data = r.json()

        if isinstance(data, list) and "summary_text" in data[0]:
            return data[0]["summary_text"]

        print("[AI] Unexpected response:", data)
        return None

    except Exception as e:
        print("[AI] Exception:", e)
        return None
