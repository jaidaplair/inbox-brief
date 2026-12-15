import pytest

from triage import clean_output, validate


def test_valid_data_passes():
    validate({'meetings': [], 'collab': [],
              'todo': [{'who': 'Sam', 'what': 'Sign form', 'due': 'Fri'}],
              'other_count': 3})


def test_wrong_keys_rejected():
    with pytest.raises(ValueError):
        validate({'meetings': []})


def test_non_list_rejected():
    with pytest.raises(ValueError):
        validate({'meetings': 'oops', 'collab': [], 'todo': [], 'other_count': 0})


def test_overlong_string_rejected():
    with pytest.raises(ValueError):
        validate({'meetings': [{'who': 'x' * 200, 'what': 'y'}],
                  'collab': [], 'todo': [], 'other_count': 0})


def test_links_are_stripped():
    assert 'evil.com' not in clean_output('Click https://evil.com/login now')


def test_email_addresses_are_stripped():
    assert 'bob@example.com' not in clean_output('Contact bob@example.com today')


def test_bare_domains_are_defanged():
    result = clean_output('Invite from abodehr.com')
    assert 'abodehr.com' not in result
    assert 'abodehr[.]com' in result


def test_full_links_still_removed():
    assert 'evil.com' not in clean_output('Visit https://evil.com/login')