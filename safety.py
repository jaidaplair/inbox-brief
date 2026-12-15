import re

# Emails whose subject matches this are dropped completely
SENSITIVE_SUBJECT = re.compile(
    r'(?i)verification code|password reset|security code|one-time|2fa|sign-in attempt')

# 13-16 digits, optionally separated by spaces or dashes (card numbers)
CARD = re.compile(r'\b(?:\d[ -]?){13,16}\b')

# the word code/otp/pin followed shortly by a 4-8 digit number
CODE = re.compile(r'(?i)(code|otp|pin)\D{0,15}(\d{4,8})')


def redact(text):
    text = CARD.sub('[REDACTED CARD]', text)
    return CODE.sub(r'\1 [REDACTED]', text)


def filter_and_redact(emails):
    safe = []
    for e in emails:
        if SENSITIVE_SUBJECT.search(e['subject']):
            continue  # dropped entirely, never sent to the LLM
        safe.append({k: redact(v) for k, v in e.items()})
    return safe