"""Keeps the programs on The Shelf (consciousnodesoftworks.neocities.org/artifacts.html) the same as their GitHub repos.

It reads The Shelf to find out what's on it: a card with id "flapjack" and a source link means /a/flapjack/ comes from that repo.
  - A file is replaced only if the copy on the site is an older version of the same file, found in that repo's own history.
    A copy that never existed in the repo was changed on purpose for the site, so it's left alone and reported.
  - If a page needs a neighbouring file that isn't on the site yet, that's carried too.
  - When a program is replaced, its card gets the new date and size. Nothing else on The Shelf is touched.
  - Nothing is ever deleted.
Usage: python3 shelf.py [look]     ("look" reports and changes nothing)"""
import hashlib, os, posixpath, re, subprocess, sys, tempfile, urllib.parse, urllib.request, json
from pathlib import Path
KEY, LOOK = os.environ.get('KEY', '').strip(), 'look' in sys.argv
SITE = 'https://consciousnodesoftworks.neocities.org/'
OK = {'.html', '.css', '.js', '.json', '.md', '.txt', '.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg', '.woff2', '.woff', '.ttf', '.mp3', '.ogg', '.wav', '.mid'}
if not KEY: print('No key yet, so nothing was done.'); sys.exit()
def api(*a):
    r = subprocess.run(['curl', '-sS', '--max-time', '600', '-K', '-', *a], input=f'header = "Authorization: Bearer {KEY}"\n', capture_output=True, text=True)
    try: j = json.loads(r.stdout)
    except ValueError: sys.exit(f'Neocities did not answer in JSON: {r.stdout[:200]} {r.stderr[:200]}')
    if j.get('result') != 'success': sys.exit(f"Neocities said no: {j.get('error_type')}: {j.get('message')}")
    return j
def get(path):
    with urllib.request.urlopen(urllib.request.Request(SITE + urllib.parse.quote(path) + '?robot=' + os.urandom(4).hex(), headers={'User-Agent': 'cnsw-robot'}), timeout=120) as r: return r.read()
def git(d, *a, raw=False):
    r = subprocess.run(['git', '-C', d, *a], capture_output=True, timeout=600)
    if r.returncode: raise RuntimeError(r.stderr.decode()[:200])
    return r.stdout if raw else r.stdout.decode()
def clone(repo, d, *a):
    r = subprocess.run(['git', 'clone', '-q', *a, f'https://github.com/{repo}', d], capture_output=True, text=True, timeout=300, env={**os.environ, 'GIT_TERMINAL_PROMPT': '0', 'GIT_LFS_SKIP_SMUDGE': '1'})
    if r.returncode: raise RuntimeError(r.stderr[:200])
def past(repo):
    """Every version of every file the repo has ever had (as git ids), and the day each file last changed. Contents aren't fetched."""
    with tempfile.TemporaryDirectory() as h:
        clone(repo, h, '--filter=blob:none', '--no-checkout')
        ids, days, day = set(), {}, ''
        for l in git(h, 'log', '--raw', '--no-renames', '--no-abbrev', '-m', '--root', '--format=@%cs').splitlines():
            if l.startswith('@'): day = l[1:]
            elif l.startswith(':'):
                meta, name = l.split('\t', 1); a, b = meta.split()[2:4]; ids |= {a, b}; days.setdefault(name, day)
        return ids, days
sha1 = lambda b: hashlib.sha1(b).hexdigest()
def send(files):
    with tempfile.TemporaryDirectory() as t:
        batch, size = [], 0
        def go():
            if batch: api(*batch, 'https://neocities.org/api/upload')
            batch.clear()
        for i, (dest, data) in enumerate(files):
            p = Path(t) / f'{i}{Path(dest).suffix}'; p.write_bytes(data)
            if batch and (size + len(data) > 20_000_000 or len(batch) >= 40): go(); size = 0
            batch += ['-F', f'{dest}=@{p}']; size += len(data)
        go()
there = {f['path']: f.get('sha1_hash') for f in api('https://neocities.org/api/list')['files'] if not f['is_directory']}
shelf = get('artifacts.html').decode()
cards = {}
for c in re.findall(r'<article[\s\S]*?</article>', shelf):
    i = re.search(r'id="([^"]+)"', c)[1]; repo = re.findall(r'href="https://github\.com/(ConsciousNode/[\w.-]+)"', c); play = re.search(r'href="/(a/[^"]+)"', c)
    if repo and i != 'kehais-studio' and any(p.startswith(f'a/{i}/') for p in there): cards[i] = (repo[-1], play and play[1])
count = dict(same=0, updated=0, added=0, own=0, gone=0, failed=0); changed = {}
for i, (repo, play) in sorted(cards.items()):
    print('·', i)
    try:
        with tempfile.TemporaryDirectory() as d:
            clone(repo, d, '--depth', '1')
            tree = {l.split('\t', 1)[1]: l.split()[2] for l in git(d, 'ls-tree', '-r', '-z', 'HEAD').split('\0') if l}
            history = None
            pre, out, pages, own = f'a/{i}/', [], [], []
            for p in sorted(x for x in there if x.startswith(pre)):
                r = p[len(pre):]
                if r not in tree: count['gone'] += 1; own.append(f'{r} (not in the repo)'); continue
                new = (Path(d) / r).read_bytes()
                if r.endswith('.html'): pages.append((r, new))
                if sha1(new) == there[p]: count['same'] += 1; continue
                if history is None: history = past(repo)
                old = get(p)
                if hashlib.sha1(b'blob %d\0' % len(old) + old).hexdigest() in history[0]: out.append((p, new)); count['updated'] += 1
                else: count['own'] += 1; own.append(f'{r} (different on purpose?)')
            seen = set()
            while pages:
                r, data = pages.pop()
                for u in re.findall(rb'(?:src|href)=["\']([^"\'#?:{}$<>]+)', data):
                    q = posixpath.normpath(posixpath.join(posixpath.dirname(r), urllib.parse.unquote(u.decode('utf8', 'ignore'))))
                    if q in tree and pre + q not in there and q not in seen and Path(q).suffix.lower() in OK:
                        seen.add(q); b = (Path(d) / q).read_bytes(); out.append((pre + q, b)); count['added'] += 1
                        if q.endswith('.html'): pages.append((q, b))
            if out or own: print(f'{i}:', *([f'   carry {p[len(pre):]} ({len(b):,} bytes)' for p, b in out] + [f'   leave {o}' for o in own]), sep='\n')
            if out and not LOOK: send(out)
            hit = [b for p, b in out if p == play]
            if hit: changed[i] = (history[1].get(play[len(pre):], ''), len(hit[0]))
    except Exception as e: count['failed'] += 1; print(f'{i}: could not do {repo}: {str(e)[:160]}')
if changed:
    human = lambda n: f'{n / 1e6:.1f} MB'.replace('.0 ', ' ') if n >= 999_500 else f'{round(n / 1000)} KB'
    live = get('artifacts.html').decode(); before = live
    for i, (day, n) in changed.items():
        def one(m):
            c = re.sub(r'data-date="[^"]*"', f'data-date="{day}"', m[0], count=1); c = re.sub(r'data-size="[^"]*"', f'data-size="{n}"', c, count=1)
            return re.sub(r'(</span> updated )[^<]*', lambda k: f'{k[1]}{day} · {human(n)}', c, count=1)
        live = re.sub(rf'<article class="card" id="{re.escape(i)}"[\s\S]*?</article>', one, live, count=1)
    print('cards to date:', {i: d for i, (d, n) in changed.items()})
    if live != before and not LOOK: send([('artifacts.html', live.encode())])
print(('Only looked. ' if LOOK else '') + f'{len(cards)} programs on The Shelf: ' + ', '.join(f'{v} {k}' for k, v in count.items()))
sys.exit(bool(count['failed']))
