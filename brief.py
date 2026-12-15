import base64
from safety import filter_and_redact
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


def load_creds():
    # Loads the permission token that auth.py saved earlier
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


'''if __name__ == '__main__':
    emails = fetch_recent_emails(load_creds())
    print(f'Found {len(emails)} emails in the last 24 hours\n')
    for e in emails:
        preview = e['body'][:100].replace('\n', ' ')
        print('Subject:', e['subject'])
        print('Preview:', preview)
        print('---')'''
if __name__ == '__main__':
    emails = fetch_recent_emails(load_creds())
    safe = filter_and_redact(emails)
    print(f'Fetched {len(emails)} emails, {len(emails) - len(safe)} dropped as sensitive\n')
    for e in safe:
        preview = e['body'][:100].replace('\n', ' ')
        print('Subject:', e['subject'])
        print('Preview:', preview)
        print('---')