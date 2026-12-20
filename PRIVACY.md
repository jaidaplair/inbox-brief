# Privacy Policy for Inbox Brief

Inbox Brief is a personal project that summarizes the owner's own Gmail inbox. It is not offered to the public.

**What it accesses:** read-only access to recent inbox messages (the last 24 hours) in the owner's Gmail account, through the gmail.readonly scope. It cannot send, delete or modify mail.

**What it does with that data:** before anything is sent, sensitive messages (such as verification codes) are removed and card numbers are masked. The remaining text is sent to the Anthropic API to be summarized, and the resulting summary is sent to the owner's Telegram account.

**What it stores:** the app does not keep a copy of email content. It does not use Gmail data for advertising and does not share it with anyone else. Run logs record only error types, never email text.

**Contact:** jaiplair@gmail.com