import os

import requests
from dotenv import load_dotenv

load_dotenv()


def send(text):
    token = os.environ['TELEGRAM_TOKEN']
    chat_id = os.environ['TELEGRAM_CHAT_ID']
    url = 'https://api.telegram.org/bot' + token + '/sendMessage'
    r = requests.post(url, json={'chat_id': chat_id, 'text': text}, timeout=15)
    r.raise_for_status()