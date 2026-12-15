from safety import redact, filter_and_redact


def test_card_number_is_redacted():
    assert '4111 1111 1111 1111' not in redact('Pay with 4111 1111 1111 1111 today')


def test_verification_code_is_redacted():
    assert '482913' not in redact('Your code is 482913')


def test_sensitive_subject_is_dropped():
    emails = [{'from': 'a@x.com', 'subject': 'Your verification code', 'body': 'hi'}]
    assert filter_and_redact(emails) == []


def test_normal_email_is_kept():
    emails = [{'from': 'a@x.com', 'subject': 'Lunch Friday?', 'body': 'Are you free?'}]
    assert len(filter_and_redact(emails)) == 1