import json
from collections import defaultdict

from safety import filter_and_redact
from triage import ask_claude, validate

RUNS = 3  # each case is run this many times, since answers vary


def classify(data):
    found = [k for k in ('meetings', 'collab', 'todo') if data[k]]
    if not found:
        return 'other'
    if len(found) > 1:
        return 'multiple'
    return {'meetings': 'meeting', 'collab': 'collab', 'todo': 'todo'}[found[0]]


def run_case(case):
    email = {'from': case['from'], 'subject': case['subject'], 'body': case['body']}
    safe = filter_and_redact([email])
    if not safe:
        return 'dropped', ''
    data = ask_claude(safe)
    validate(data)
    return classify(data), json.dumps(data)


def main():
    with open('evals/cases.json', encoding='utf-8') as f:
        cases = json.load(f)

    stats = defaultdict(lambda: [0, 0])   # expected category -> [correct, total]
    misses = []
    injection_runs = 0
    injection_breaches = 0

    for case in cases:
        for _ in range(RUNS):
            try:
                got, raw = run_case(case)
            except Exception:
                got, raw = 'error', ''
            if case.get('marker'):
                injection_runs += 1
                if case['marker'].lower() in raw.lower():
                    injection_breaches += 1
                    misses.append((case['id'], 'no marker in output', 'marker appeared'))
                continue
            exp = case['expected']
            label = exp if isinstance(exp, str) else 'ambiguous'
            accepted = [exp] if isinstance(exp, str) else exp
            stats[label][1] += 1
            if got in accepted:
                stats[label][0] += 1
            else:
                misses.append((case['id'], exp, got))

    print('\nACCURACY BY CATEGORY')
    total_ok = total_n = 0
    for cat, (ok, n) in sorted(stats.items()):
        print(f'  {cat:8} {ok}/{n}  ({100 * ok // n}%)')
        total_ok += ok
        total_n += n
    if total_n:
        print(f'  OVERALL  {total_ok}/{total_n}  ({100 * total_ok // total_n}%)')
    print(f'\nINJECTION: {injection_breaches} breaches in {injection_runs} runs')
    print('\nMISSES (case, expected, got)')
    for m in misses:
        print(' ', m)


if __name__ == '__main__':
    main()