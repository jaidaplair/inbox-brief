import base64
import json
import sys
import os
from formatter import format_brief
from sender import send
from triage import ask_claude, validate
from safety import filter_and_redact
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


def load_creds():
    # In the cloud, the token comes from a secret. Locally, from token.json.
    raw = os.environ.get('GOOGLE_TOKEN_JSON')
    if raw:
        return Credentials.from_authorized_user_info(json.loads(raw), SCOPES)
    return Credentials.from_authorized_user_file('token.json', SCOPES)


def extract_text(payload):
    # An email is a tree of parts. We want the plain-text one.
    if payload.get('mimeType') == 'text/plain' and payload['body'].get('data'):
        return base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8', errors='replace')
    for part in payload.get('parts', []):
        text = extract_text(part)
        if text:
            return text
    return ''


def fetch_recent_emails(creds):
    service = build('gmail', 'v1', credentials=creds)
    resp = service.users().messages().list(
        userId='me', q='newer_than:1d in:inbox', maxResults=50).execute()

    emails = []
    for m in resp.get('messages', []):
        msg = service.users().messages().get(
            userId='me', id=m['id'], format='full').execute()
        headers = {h['name']: h['value'] for h in msg['payload']['headers']}
        emails.append({
            'from': headers.get('From', ''),
            'subject': headers.get('Subject', ''),
            'body': extract_text(msg['payload'])[:3000],
        })
    return emails
'''
Runs the stages in order: fetch, filter and redact, Claude, validate, then format and send. 
If any stage fails, the except branch prints only the error type to your terminal and sends a fixed failure message, with no email content in it.
The inner try around the failure message means that if Telegram itself is the thing that broke, the program ends quietly instead of crashing again.
'''
def main():
    try:
        emails = fetch_recent_emails(load_creds())
        safe = filter_and_redact(emails)
        data = ask_claude(safe)
        validate(data)
        send(format_brief(data))
    except Exception as e:
        # Log only the error type, never email content
        print('run failed:', type(e).__name__, file=sys.stderr)
        try:
            send('Inbox Brief failed today. Check the logs.')
        except Exception:
            pass


if __name__ == '__main__':
    main()