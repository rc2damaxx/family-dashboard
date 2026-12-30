"""Checks daily.json before publishing. Run: python3 tools/check_daily.py [old daily.json to compare with]

Fails if an entry repeats, is badly formed, or if an entry that was already published moved or changed
(the page picks today's entry by its position, so new entries may only be added on the end)."""
import datetime, json, re, sys
FIELDS = {'facts': None, 'words': 4, 'spanish': 5, 'quotes': 3}
data = json.load(open('daily.json', encoding='utf-8'))
old = json.load(open(sys.argv[1], encoding='utf-8')) if len(sys.argv) > 1 else {}
norm = lambda t: re.sub(r'\W+', ' ', t.lower()).strip()
errors = []
for name, size in FIELDS.items():
    L = data[name]; items = L['items']; seen = {norm(t) for t in L.get('used', [])}
    for i, e in enumerate(items):
        ok = isinstance(e, str) and e.strip() if size is None else (
            isinstance(e, list) and len(e) == size and all(isinstance(x, str) and x.strip() for x in e))
        if not ok: errors.append(f'{name}[{i}] is badly formed: {e!r}'); continue
        key = norm(e if size is None else e[0])
        if key in seen: errors.append(f'{name}[{i}] repeats: {key}')
        seen.add(key)
    if name in old and (old[name]['start'] != L['start'] or items[:len(old[name]['items'])] != old[name]['items']):
        errors.append(f'{name}: a published entry or the start date changed; only add to the end')
    last = datetime.date.fromisoformat(L['start']) + datetime.timedelta(days=len(items) - 1)
    print(f'{name}: {len(items)} entries, last new one on {last}, {(last - datetime.date.today()).days} days left')
print('\n'.join(errors) or 'All good'); sys.exit(bool(errors))
