import requests
import time
TARGET_URL = "https://www.roblox.com/users/4228188606/friends#!/following"
DISCORD_WEBHOOK = "https://discord.com/api/webhooks/1458663559020941436/CGoR9T_dAPPaJ1ERCA8eoLJq8p2zMwEN9k1a007Mb6dLecrVzU6Q0mFXW7q_uYQAjO-N"

headers = {
    "User-Agent": "Mozilla/5.0"
}

already_notified = False

def notify():
    data = {
        "content": "🔔 **マラカイト** が **タイタンタワーディフェンス** を遊んでいます！"
    }
    requests.post(DISCORD_WEBHOOK, json=data)

while True:
    try:
        res = requests.get(TARGET_URL, headers=headers, timeout=10)
        html = res.text

        playing = (
            "Titan Tower Defense" in html
            or "タイタンタワーディフェンス" in html
        )

        if playing and not already_notified:
            notify()
            already_notified = True

        if not playing:
            already_notified = False

    except Exception as e:
        print("エラー:", e)

    time.sleep(60)  # 1分ごと
