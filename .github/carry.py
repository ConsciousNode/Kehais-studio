"""Carries the studio to consciousnodesoftworks.neocities.org through Neocities' own API.
  cupboard/  ->  /cupboard/
  index.html, works/, comics/  ->  /a/kehais-studio/
Only files that are new or different are sent, pictures before pages. Nothing is ever deleted."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
KEY = os.environ.get('KEY', '').strip()
if not KEY: print('No key yet, so nothing was sent.'); sys.exit()
OK = {'.html', '.css', '.js', '.json', '.md', '.txt', '.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg', '.woff2', '.woff', '.ttf'}
def api(*a):
    r = subprocess.run(['curl', '-sS', '--max-time', '300', '-K', '-', *a], input=f'header = "Authorization: Bearer {KEY}"\n', capture_output=True, text=True)
    try: j = json.loads(r.stdout)
    except ValueError: sys.exit(f'Neocities did not answer in JSON: {r.stdout[:200]} {r.stderr[:200]}')
    if j.get('result') != 'success': sys.exit(f"Neocities said no: {j.get('error_type')}: {j.get('message')}")
    return j
there = {f['path']: f.get('sha1_hash') for f in api('https://neocities.org/api/list')['files'] if not f['is_directory']}
want = {}
for p in sorted(Path('.').rglob('*')):
    if not p.is_file() or p.suffix.lower() not in OK: continue
    if p.parts[0] == 'cupboard': want[p.as_posix()] = p
    elif p.parts[0] in ('works', 'comics') or p.as_posix() == 'index.html': want['a/kehais-studio/' + p.as_posix()] = p
send = [(d, p) for d, p in want.items() if there.get(d) != hashlib.sha1(p.read_bytes()).hexdigest()]
send.sort(key=lambda x: (x[1].suffix == '.html', x[0]))
print(f'{len(want)} files looked after, {len(send)} to send')
batch, size = [], 0
def go():
    global batch, size
    if batch:
        api(*[a for d, p in batch for a in ('-F', f'{d}=@"{p}"')], 'https://neocities.org/api/upload')
        for d, _ in batch: print('  sent', d)
    batch, size = [], 0
for d, p in send:
    batch.append((d, p)); size += p.stat().st_size
    if len(batch) >= 20 or size > 8_000_000: go()
go()
now = {f['path']: f.get('sha1_hash') for f in api('https://neocities.org/api/list')['files'] if not f['is_directory']}
wrong = [d for d, p in want.items() if now.get(d) != hashlib.sha1(p.read_bytes()).hexdigest()]
print('Everything matches.' if not wrong else f'NOT matching: {wrong}'); sys.exit(bool(wrong))
