import requests
import json
import os

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

def send_message(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={
        "chat_id": CHAT_ID,
        "text": msg
    })

# Replace with your BookMyShow URL
URL = "PASTE_MOVIE_URL_HERE"

r = requests.get(URL)

if "IMAX" in r.text:
    send_message("🚨 Check The Odyssey IMAX shows now. Page updated!")
