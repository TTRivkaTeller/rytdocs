#!/usr/bin/env python3
"""Launch checklist for rytdocs.com (run after build.py): broken internal links, one H1, title/description lengths, canonical, JSON-LD, images, external requests."""
import os, re, json, sys
from html.parser import HTMLParser
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://rytdocs.com'


class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.links = []; s.ids = set(); s.h1 = 0; s.title = ''; s.in_title = False; s.meta = {}; s.canon = None; s.ld = []; s.in_ld = False; s.imgs = []; s.ext = []; s.lang = None; s.dir = None; s.alt = {}
    def handle_starttag(s, tag, a):
        a = dict(a)
        if 'id' in a: s.ids.add(a['id'])
        if tag == 'html': s.lang = a.get('lang'); s.dir = a.get('dir')
        if tag == 'link' and a.get('rel') == 'alternate' and a.get('hreflang'): s.alt[a['hreflang']] = a.get('href')
        if tag == 'a' and a.get('href'): s.links.append(a['href'])
        if tag == 'h1': s.h1 += 1
        if tag == 'title': s.in_title = True
        if tag == 'meta' and (a.get('name') or a.get('property')): s.meta[a.get('name') or a.get('property')] = a.get('content', '')
        if tag == 'link' and a.get('rel') == 'canonical': s.canon = a.get('href')
        if tag == 'link' and a.get('href', '').startswith('http') and a.get('rel') in ('stylesheet', 'preconnect'): s.ext.append(a['href'])
        if tag == 'script' and a.get('src', '').startswith('http'): s.ext.append(a['src'])
        if tag == 'script' and a.get('type') == 'application/ld+json': s.in_ld = True; s.ld.append('')
        if tag == 'img': s.imgs.append(a)
    def handle_endtag(s, tag):
        if tag == 'title': s.in_title = False
        if tag == 'script': s.in_ld = False
    def handle_data(s, d):
        if s.in_title: s.title += d
        if s.in_ld: s.ld[-1] += d


pages = {}
for dp, dn, fn in os.walk(ROOT):
    if any(x in dp for x in ('.git', '_src', 'assets', 'app-testing')): continue      # app-testing is a private, unlisted folder of test builds, not part of the marketing site
    for f in fn:
        if f.endswith('.html'):
            p = os.path.join(dp, f); rel = os.path.relpath(p, ROOT).replace('\\', '/')
            url = '/' + (rel[:-10] if rel.endswith('index.html') else rel)
            parser = P(); parser.feed(open(p, encoding='utf-8').read()); pages[url or '/'] = (rel, parser)
def exists(path):
    path = path.split('#')[0].split('?')[0]
    if path in pages: return True
    q = path.rstrip('/')
    return os.path.exists(os.path.join(ROOT, q.lstrip('/'))) and os.path.isfile(os.path.join(ROOT, q.lstrip('/')))
bad = 0
for url, (rel, p) in sorted(pages.items()):
    issues = []
    if rel.startswith('app-privacy-policy') or rel == '404.html': continue          # the existing app policy page is left as it was
    t = p.title.strip()
    if p.h1 != 1: issues.append(f'{p.h1} H1')
    if not 20 <= len(t) <= 70: issues.append(f'title {len(t)} chars')
    d = p.meta.get('description', '')
    if not 70 <= len(d) <= 165: issues.append(f'description {len(d)} chars')
    if not p.canon or not p.canon.startswith(BASE): issues.append('canonical')
    for k in ('og:title', 'og:description', 'og:image', 'twitter:card'):
        if k not in p.meta: issues.append('missing ' + k)
    for blob in p.ld:
        try: json.loads(blob)
        except Exception as e: issues.append('bad json-ld: ' + str(e)[:40])
    if p.ext: issues.append('external requests: ' + ', '.join(p.ext))
    want = 'he' if url.startswith('/he') else 'en'
    if p.lang != want or p.dir != ('rtl' if want == 'he' else 'ltr'): issues.append(f'html lang/dir {p.lang}/{p.dir}')
    if rel != '404.html':
        for k in ('en', 'he', 'x-default'):
            if k not in p.alt: issues.append('missing hreflang ' + k)
        if p.alt.get('en') and p.alt.get('he') and (BASE + url) not in (p.alt['en'], p.alt['he']): issues.append('hreflang does not include itself')
    for h in p.links:
        if h.startswith(('http', 'mailto:', 'tel:')): continue
        base, _, frag = h.partition('#')
        target = base or url
        if not exists(target if target.startswith('/') else '/' + target): issues.append('broken link ' + h)
        elif frag and (target if target.startswith('/') else '/' + target) in pages and frag not in pages[target if target.startswith('/') else '/' + target][1].ids: issues.append('missing anchor ' + h)
    for im in p.imgs:
        if not im.get('alt') and im.get('alt') != '': issues.append('image without alt')
    status = 'ok ' if not issues else 'FIX'
    if issues: bad += 1
    print(f'{status} {url:62s} title={len(t):3d} desc={len(d):3d}' + ('  ' + '; '.join(issues) if issues else ''))
print('\n%d pages checked, %d with issues' % (len(pages) - 1, bad))
import subprocess
name_hits = [f for f in subprocess.run(['git', '-C', ROOT, 'grep', '-Il', '-ie', 'ri' + 'vka', '--', '.'], capture_output=True, text=True).stdout.split()]
print('files containing the owner\'s first name:', name_hits or 'none')
for f in ('sitemap.xml', 'robots.txt', 'llms.txt', 'favicon.ico', 'og-image.png', '404.html', 'CNAME'): print(('ok  ' if os.path.exists(os.path.join(ROOT, f)) else 'MISSING ') + f)
sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
missing = [u for u in pages if u not in ('/404.html',) and not u.startswith('/app-privacy') and BASE + u not in sm]
en_only = [u for u in pages if not u.startswith('/he') and u not in ('/404.html',) and not u.startswith('/app-privacy') and ('/he' + (u if u != '/' else '/')) not in pages]
print('English pages without a Hebrew twin:', en_only or 'none')
print('pages missing from sitemap:', missing or 'none')
sys.exit(1 if bad else 0)
