"""Builds docs.hibra.org into public/: plain pages, no server program and no database.

    python build.py            from what content/ holds
    python build.py --export   first reads the commands and the menu again from the firewall's code
    python build.py --zip      also packs public/ as docs-hibra-org.zip, for cPanel

Run it with --export after every change to the firewall's CLI, API or menu.
"""
import hashlib, html, json, os, re, shutil, subprocess, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
FIREWALL = os.environ.get('HIBRA_FIREWALL', os.path.join(HERE, '..', 'Firewall'))
SITE, OUT_DIR = 'https://docs.hibra.org', os.path.join(HERE, 'public')
sys.path.insert(0, os.path.join(HERE, 'content'))


def export():
    out = subprocess.run(['go', 'run', './cmd/fw-docs'], cwd=os.path.join(FIREWALL, 'backend'), check=True, capture_output=True).stdout
    json.loads(out)
    with open(os.path.join(HERE, 'content', 'cli.json'), 'wb') as f: f.write(out)
    nav = open(os.path.join(FIREWALL, 'ui', 'src', 'lib', 'nav.ts'), encoding='utf-8').read()
    secs = {m[1]: [x.replace("\\'", "'") for x in re.findall(r"label: '((?:[^'\\]|\\.)+)'", m[3])]
            for m in re.finditer(r"id: '([A-Z]+)',\s*label: '([^']+)',\s*items: \[(.*?)\n\t\t\]", nav, re.S)}
    with open(os.path.join(HERE, 'content', 'menu.json'), 'w', encoding='utf-8', newline='\n') as f: json.dump(secs, f, indent=1, ensure_ascii=False)


if '--export' in sys.argv: export()

from topics import TOPICS, OUT
from guide import GUIDE, check
from docs import DOCS, PATH, SEC

CLI = json.load(open(os.path.join(HERE, 'content', 'cli.json'), encoding='utf-8'))
e = lambda s: html.escape(s, quote=True)
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower().replace('’', '').replace("'", '')).strip('-')

# --- what must hold before anything is written
where = {w: n for n, _, ws in TOPICS for w in ws.split()}
lost = []
for c in CLI:
    w = c['Path'].split(); o = w[2:] if w[0] == 'turn' else w[1:]
    if o[:1] == ['settings']: o = o[1:]
    if w[0] == 'restore': o = ['version']
    if c['Path'] == 'change unlock password': o = ['unlock-password']
    c['topic'] = where.get(o[0] if o else w[0])
    c['verb'] = ' '.join(w[:2]) if w[0] == 'turn' else w[0]
    c['url'] = f"/cli/commands/{slug(c['Path'])}/"
    if not c['topic']: lost.append(c['Path'])
if lost: sys.exit('These commands have no topic; add their word to content/topics.py: ' + ', '.join(lost))
if len({c['url'] for c in CLI}) != len(CLI): sys.exit('Two commands have the same address.')
check([c['Path'] for c in CLI])
ALL = [d for g in DOCS for d in g[1]]
used = {x for d in ALL if d['n'] == 'Administrator guide' for c in d['c'] for x in c['s']}
missing = [x for s in SEC.values() for x in s if x not in used]
if missing: sys.exit('The firewall has menu pages the administrator guide does not name: ' + ', '.join(missing))

# --- addresses
for p in GUIDE: p['url'] = '/cli/' if p is GUIDE[0] else f"/cli/{slug(p['n'])}/"
for d in ALL:
    for c in d['c']: c['url'] = f"/{d['u']}/" if c is d['c'][0] else f"/{d['u']}/{slug(c['n'])}/"
doc_url = {d['n']: f"/{d['u']}/" for d in ALL}
GROUPS = list(dict.fromkeys(p['g'] for p in GUIDE))
topic_url = {n: f"/cli/topics/{slug(n)}/" for n, _, _ in TOPICS}

MARK = re.search(r'<symbol.*?</symbol>', open(os.path.join(HERE, 'content', 'mark.svg'), encoding='utf-8').read(), re.S).group(0)
use = lambda size='': f'<svg {size} viewBox="5 11.5 190 184" aria-hidden="true"><use href="#mark"/></svg>'
FIND_BOX = '<div class="find"><input type="search" placeholder="Search the documentation" aria-label="Search the documentation" autocomplete="off"><div class="res" hidden></div></div>'
pages = {}


def page(url, title, about, body, on='', cls='', index=True):
    if url in pages: sys.exit('Two pages have the address ' + url)
    nav = ''.join(f'<a href="{h}"{" class=on" if on == n else ""}>{n}</a>' for n, h in (('All documents', '/'), ('CLI', '/cli/'), ('API', '/api/')))
    full = 'HibraOS documentation' if url == '/' else f'{title} - HibraOS documentation'
    robots = '' if index else '<meta name="robots" content="noindex">\n'
    pages[url] = dict(index=index, html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(about)}">
{robots}<link rel="canonical" href="{SITE}{url}">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(about)}"><meta property="og:url" content="{SITE}{url}"><meta property="og:image" content="{SITE}/og.jpg">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/docs.css?@@V@@">
<script src="/docs.js?@@V@@" defer></script>
</head>
<body class="{cls}">
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{MARK}</svg>
<a class="skip" href="#main">Skip to the text</a>
<header class="hd"><a class="wm" href="/" aria-label="HibraOS documentation">{use('width="30" height="29"')}<span>Hibra<b>OS</b></span></a><span class="what">Documentation</span><nav aria-label="Documents">{nav}</nav>{'' if cls == 'home' else FIND_BOX}<a class="site" href="https://www.hibra.org/">hibra.org</a></header>
{body}
</body>
</html>
''')


# --- pieces
def term(t):
    out = []
    for l in t.split('\n'):
        m = re.match(r'([>$]) (.*)', l)
        line, _, note = m[2].partition('  # ') if m else (l, '', '')
        out.append((f'<s>{e(m[1])} </s>' if m else '') + e(line) + (f'  <i># {e(note)}</i>' if note else ''))
    return '<pre>' + '\n'.join(out) + '</pre>'


val = lambda s: re.sub(r'&lt;.*?&gt;', lambda m: f'<u>{m[0]}</u>', e(s))


def table(head, rows):
    return ('<div class="tb"><table><thead><tr>' + ''.join(f'<th>{e(h)}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>')


def block(b):
    k = b[0]
    if k == 'p': return f'<p>{e(b[1])}</p>'
    if k == 'h': return f'<h2>{e(b[1])}</h2>'
    if k == 'note': return f'<p class="note">{e(b[1])}</p>'
    if k == 'term': return term(b[1])
    if k == 'steps':
        return '<ol>' + ''.join(f'<li><div>{e(s[0])}</div>' + (f'<p>{e(s[1])}</p>' if s[1] else '') + (term(s[2]) if len(s) > 2 else '') + '</li>' for s in b[1]) + '</ol>'
    return table(b[1], [[e(c) for c in r] for r in b[2]])


def link(url, text, on): return f'<a href="{url}"{" class=on aria-current=page" if on else ""}>{e(text)}</a>'
def bar(sign, words): return f'<div class="line"><s>{e(sign)}</s><div class="t">{words}</div><button class="copy" type="button">Copy</button></div>'
def nxt(url, text): return f'<a class="next" href="{url}">Next: {e(text)}</a>'


def frame(left, mid, view, foot=''):
    return (f'<button class="menu" type="button" aria-expanded="false">Contents</button><div class="x{"" if foot else " nobar"}">'
            f'<nav class="col t" aria-label="Contents">{left}</nav><nav class="col c" aria-label="In this part">{mid}</nav>'
            f'<main class="view" id="main" tabindex="-1">{view}</main></div>{foot}')


def parts(u):
    """The form of a command, cut at its outermost brackets: (text, may be left out)."""
    u, out, d, cur, inside = re.sub(r'\s+', ' ', u or '').strip(), [], 0, '', False
    for ch in u:
        if ch == '[' and d == 0:
            if cur.strip(): out.append((cur.strip(), False))
            cur, inside, d = '', True, 1
            continue
        if ch == '[' and inside: d += 1
        if ch == ']' and inside:
            d -= 1
            if d == 0:
                out.append((cur.strip(), True)); cur, inside = '', False
                continue
        cur += ch
    if cur.strip(): out.append((cur.strip(), False))
    return out


def cli_left(on):
    return ('<h4>Start here</h4>' + ''.join(link(next(p['url'] for p in GUIDE if p['g'] == g), g, g == on) for g in GROUPS)
            + '<h4>Commands by topic</h4>' + ''.join(link(topic_url[n], n, n == on) for n, _, _ in TOPICS))


# --- the CLI's guides
for k, p in enumerate(GUIDE):
    mid = f"<h4>{p['g']}</h4>" + ''.join(link(q['url'], q['n'], q is p) for q in GUIDE if q['g'] == p['g'])
    n = GUIDE[k + 1] if k + 1 < len(GUIDE) else None
    view = (f"<h1>{e(p['n'])}</h1><p class=\"lead\">{e(p['lead'])}</p>" + ''.join(map(block, p['b']))
            + (nxt(n['url'], n['n']) if n else nxt(topic_url[TOPICS[0][0]], TOPICS[0][0])))
    page(p['url'], p['n'], p['lead'], frame(cli_left(p['g']), mid, view, bar(p['bar'][0], val(p['bar'][2:]))), 'CLI')

# --- topics and commands
HOW = {'view': 'Works as soon as you are signed in.', 'admin': 'Type unlock first.',
       'edit': 'Type unlock, then edit. It works on the draft; apply makes the draft take effect.'}
badge = lambda l: f'<span class="lv {l}-level">{l.capitalize()}</span>'
for n, lead, _ in TOPICS:
    cs = [c for c in CLI if c['topic'] == n]
    verbs = list(dict.fromkeys(c['verb'] for c in cs))
    cs.sort(key=lambda c: verbs.index(c['verb']))
    mid = lambda on: ''.join(f'<h4>{v}</h4>' + ''.join(link(c['url'], c['Path'], c is on) for c in cs if c['verb'] == v) for v in verbs)
    rows = [[f'<a href="{c["url"]}">{e(c["Path"])}</a>', e(c['Help']), badge(c['Level'])] for c in cs]
    page(topic_url[n], n, lead, frame(cli_left(n), mid(None), f'<h1>{e(n)}</h1><p class="lead">{e(lead)}</p>' + table(['Command', 'What it does', 'Level'], rows)), 'CLI')
    for c in cs:
        ps = parts(c['Usage'])
        chips = ''.join(f'<button type="button" data-o="{i}" aria-pressed="false">{e(t)}</button>' for i, (t, o) in enumerate(ps) if o)
        ex = '\n'.join('> ' + x for x in c['Examples'] or [c['Path']])
        view = (f"<h1>{e(c['Path'])}</h1>{badge(c['Level'])}<p>{e(c['Help'])}. {e(c['More'])}</p><p class=\"how\">{HOW[c['Level']]}</p>"
                + (f'<h2>Add what you need to the line below</h2><div class="chips">{chips}</div>' if chips else '')
                + f'<h2>Examples</h2>{term(ex)}' + (f"<h2>What you see</h2>{term(OUT[c['Path']])}" if c['Path'] in OUT else ''))
        words = e(c['Path']) + ''.join(f'<u{f" data-i={i} hidden" if o else ""}> {e(t)}</u>' for i, (t, o) in enumerate(ps))
        page(c['url'], c['Path'], f"{c['Help']}. HibraOS command, with its form and examples.", frame(cli_left(n), mid(c), view, bar('>', words)), 'CLI')


# --- the other documents
def doc_left(on): return ''.join(f'<h4>{g[0]}</h4>' + ''.join(link(doc_url[d['n']], d['n'], d is on) for d in g[1]) for g in DOCS)


for i, d in enumerate(ALL):
    for k, c in enumerate(d['c']):
        n = d['c'][k + 1] if k + 1 < len(d['c']) else None
        after = nxt(n['url'], n['n']) if n else nxt(doc_url[ALL[i + 1]['n']], ALL[i + 1]['n']) if i + 1 < len(ALL) else ''
        text = c.get('b')  # a chapter whose text is written has blocks, as the CLI's guides have
        body = ''.join(map(block, text)) if text else '<h2>In this chapter</h2><ul class="toc">' + ''.join(f'<li>{e(x)}</li>' for x in c['s']) + '</ul>'
        mid = f"<h4>{e(d['n'])}</h4>" + ''.join(link(x['url'], x['n'], x is c) for x in d['c'])
        title = c['n'] if c['n'] == d['n'] else f"{c['n']} - {d['n']}"
        page(c['url'], title, c['l'], frame(doc_left(d), mid, f"<h1>{e(c['n'])}</h1><p class=\"lead\">{e(c['l'])}</p>{body}{after}"), 'API' if d['n'] == 'API' else '', index=bool(text))

# --- the front page
two = [('CLI', f'The command line, from turning on SSH to every command. {len(CLI)} commands in {len(TOPICS)} topics.', '$ ssh admin@192.168.1.1\n> show interfaces', 'Open the CLI documentation'),
       ('API', 'Read and change the firewall from your own programs, with a key that has only the rights you give it.', 'GET /api/v1/system/status\nAuthorization: Bearer <your key>', 'Open the API documentation')]
steps = ''.join(f'<li><a href="{doc_url[p[0]]}"><span>{e(p[1])}</span><small>{e(p[2])}</small></a></li>' for p in PATH)
every = ''.join(f'<section><h2>{g[0]}</h2>' + ''.join(f'<a href="{doc_url[d["n"]]}"><span>{e(d["n"])}</span><small>{e(d["t"])}</small></a>' for d in g[1]) + '</section>' for g in DOCS)
tools = ''.join(f'<section><h2><a href="{doc_url[n]}">{n}</a></h2><p>{e(p)}</p>{term(t)}<a href="{doc_url[n]}">{l}</a></section>' for n, p, t, l in two)
page('/', 'HibraOS documentation', 'Install HibraOS, run it, and connect it to your own programs: guides, every command of the CLI, and the API.',
     f'<main id="main" tabindex="-1"><div class="top">{use()}<h1>HibraOS documentation</h1><p>Install it, run it, and connect it to your own programs.</p>{FIND_BOX}</div>\n'
     f'<ol class="path">{steps}</ol>\n<div class="rest">{every}</div>\n<div class="duo">{tools}</div></main>', 'All documents', 'home')
page('/404.html', 'Page not found', 'This page is not here.', '<main id="main" class="lost" tabindex="-1"><h1>This page is not here</h1><p>It may have moved. Search for it above, or start from the <a href="/">front page</a>.</p></main>', index=False)

# --- search: documents and chapters, the guides, then commands
find = []
for d in ALL:
    find.append([d['n'], 'Document', doc_url[d['n']], d['t']])
    for c in d['c']:
        if c['n'] != d['n']: find.append([c['n'], d['n'], c['url'], c['l']])
        find += [[x, f"{d['n']}, {c['n']}", c['url'], ''] for x in c['s']]
find += [[p['n'], 'CLI', p['url'], p['k'] + ' ' + p['lead']] for p in GUIDE]
find += [[n, 'CLI topic', topic_url[n], t] for n, t, _ in TOPICS]
find += [[c['Path'], 'CLI command', c['url'], c['Help']] for c in CLI]

# --- write
shutil.rmtree(OUT_DIR, ignore_errors=True)
shutil.copytree(os.path.join(HERE, 'static'), OUT_DIR)
v = hashlib.sha256(b''.join(open(os.path.join(HERE, 'static', f), 'rb').read() for f in ('docs.css', 'docs.js')) + json.dumps(find).encode()).hexdigest()[:10]


def write(path, text):
    f = os.path.join(OUT_DIR, path.lstrip('/'))
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, 'w', encoding='utf-8', newline='\n') as h: h.write(text)


for url, p in pages.items(): write(url if url.endswith('.html') else url + 'index.html', p['html'].replace('@@V@@', v))
write('search.json', json.dumps(find, ensure_ascii=False, separators=(',', ':')))
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + ''.join(f'  <url><loc>{SITE}{u}</loc></url>\n' for u, p in pages.items() if p['index']) + '</urlset>\n')
# every link inside the site must lead somewhere
to = {h for p in pages.values() for h in re.findall(r'(?:href|src)="(/[^"#?]*)', p['html'])} | {f[2] for f in find}
bad = [h for h in to if h not in pages and not os.path.isfile(os.path.join(OUT_DIR, h.lstrip('/')))]
if bad: sys.exit('Links that lead nowhere: ' + ', '.join(sorted(bad)))
if '--zip' in sys.argv:
    with zipfile.ZipFile(os.path.join(HERE, 'docs-hibra-org.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _, fs in os.walk(OUT_DIR):
            for f in sorted(fs): z.write(os.path.join(root, f), os.path.relpath(os.path.join(root, f), OUT_DIR).replace(os.sep, '/'))
print(f'{len(pages)} pages, {len(CLI)} commands, {sum(p["index"] for p in pages.values())} pages with their text written, {len(find)} search entries')
