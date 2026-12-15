from formatter import format_brief


def test_links_are_removed_from_brief():
    data = {'meetings': [{'who': 'Sam', 'what': 'See https://evil.com now', 'when': 'Tue'}],
            'collab': [], 'todo': [], 'other_count': 2}
    assert 'evil.com' not in format_brief(data)


def test_domains_are_defanged_in_brief():
    data = {'meetings': [], 'collab': [],
            'todo': [{'who': 'Amazon', 'what': 'Invite from abodehr.com', 'due': ''}],
            'other_count': 0}
    brief = format_brief(data)
    assert 'abodehr.com' not in brief
    assert 'abodehr[.]com' in brief


def test_empty_brief_says_nothing_needs_you():
    data = {'meetings': [], 'collab': [], 'todo': [], 'other_count': 5}
    assert 'Nothing needs you' in format_brief(data)


def test_empty_due_is_hidden():
    data = {'meetings': [], 'collab': [],
            'todo': [{'who': 'Landlord', 'what': 'Sign form', 'due': ''}],
            'other_count': 0}
    assert '(due' not in format_brief(data)