from datetime import date

from triage import clean_output


def format_brief(data):
    today = date.today().strftime('%a %b %d')
    needs = len(data['meetings']) + len(data['todo']) + len(data['collab'])

    lines = [f'☀️ Inbox Brief · {today}']
    if needs:
        lines.append(f'{needs} thing(s) need your attention today!')
    else:
        lines.append('Nothing needs your attention today!')

    if data['meetings']:
        lines.append('')
        lines.append('📅 Meetings')
        for m in data['meetings']:
            when = clean_output(m.get('when', ''))
            suffix = f' ({when})' if when else ''
            lines.append(f"• {clean_output(m.get('who', ''))}: {clean_output(m.get('what', ''))}{suffix}")

    if data['todo']:
        lines.append('')
        lines.append('✅ To do')
        for t in data['todo']:
            due = clean_output(t.get('due', ''))
            suffix = f' (due {due})' if due else ''
            lines.append(f"• {clean_output(t.get('who', ''))}: {clean_output(t.get('what', ''))}{suffix}")

    if data['collab']:
        lines.append('')
        lines.append('🤝 Collaboration')
        for c in data['collab']:
            lines.append(f"• {clean_output(c.get('who', ''))}: {clean_output(c.get('what', ''))}")

    lines.append('')
    lines.append(f"+{data['other_count']} other emails, nothing needs your attention.")
    return '\n'.join(lines)