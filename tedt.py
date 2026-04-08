import requests
import time
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
ONESIGNAL_APP_ID = os.getenv("ONESIGNAL_APP_ID")
ONESIGNAL_API_KEY = os.getenv("ONESIGNAL_API_KEY")

TELEGRAM_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

def get_updates(offset=None):
    print("BOT_TOKEN:", BOT_TOKEN)
    print("ONESIGNAL_APP_ID:", ONESIGNAL_APP_ID)
    print("ONESIGNAL_API_KEY:", ONESIGNAL_API_KEY)
    url = f"{TELEGRAM_URL}/getUpdates"
    params = {"timeout": 100, "offset": offset}
    return requests.get(url, params=params).json()

def send_push(url):
    headers = {
        "Authorization": f"Basic {ONESIGNAL_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "app_id": ONESIGNAL_APP_ID,
        "included_segments": ["Total Subscriptions"],
        "headings": {"en": "Open Link"},
        "contents": {"en": url},
        "url": url
    }

    r = requests.post(
        "https://onesignal.com/api/v1/notifications",
        json=payload,
        headers=headers
    )

    print("Push response:", r.json())

def main():
    offset = None

    while True:
        updates = get_updates(offset)

        if "result" in updates:
            for update in updates["result"]:
                offset = update["update_id"] + 1

                if "message" in update:
                    text = update["message"].get("text", "")

                    print("Received:", text)

                    if text.startswith("/open"):
                        parts = text.split(" ", 1)
                        if len(parts) > 1:
                            send_push(parts[1])

        time.sleep(1)

if __name__ == "__main__":
    main()