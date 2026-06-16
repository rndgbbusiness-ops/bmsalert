import requests
import json
import os

BOT_TOKEN = os.environ["8858864908:AAFxf9vKaQ7Ww3_LrAeejMpY9sCU08_1TnU"]
CHAT_ID = os.environ["8858864908"]

def send_message(msg):
    url = f"https://api.telegram.org/bot{8858864908:AAFxf9vKaQ7Ww3_LrAeejMpY9sCU08_1TnU}/sendMessage"
    requests.post(url, json={
        "chat_id": 8858864908,
        "text": msg
    })

# Replace with your BookMyShow URL
URL = "https://in.bookmyshow.com/movies/coimbatore/the-odyssey/ET00452034"

r = requests.get(URL)

if "IMAX" in r.text:
    send_message("🚨 Check The Odyssey IMAX shows now. Page updated!")
