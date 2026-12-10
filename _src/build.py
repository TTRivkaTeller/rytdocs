#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds rytdocs.com (static pages for GitHub Pages) into the repository root, in English (/) and Hebrew (/he/).   python _src/build.py
Folders starting with an underscore are not published by GitHub Pages. Every page has its own title, description, canonical URL, hreflang pair,
social tags and structured data; sitemap.xml, robots.txt, llms.txt and a bilingual 404.html are generated too."""
import os, sys, json, html, shutil
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H); sys.path.insert(0, H)
from i18n import T
import content_pages as CPE, content_pages_he as CPH, content_blog as CBE, content_blog_he as CBH

BASE = 'https://rytdocs.com'
TODAY = '2026-12-01'
FORM = 'https://formspree.io/f/xeovjypz'          # the contact form endpoint that was already on the site
TURNSTILE_SITE_KEY = '0x4AAAAAAGcm2Oub48qxPNXY'                         # Cloudflare Turnstile site key (public). Empty = captcha off.
OG = BASE + '/og-image.png'
esc = html.escape
import hashlib
def _ver():
    h = hashlib.md5()
    for f in (os.path.join(ROOT, 'assets', 'site.css'), os.path.join(ROOT, 'assets', 'site.js'), os.path.join(H, 'analytics.template.js'), os.path.join(H, 'analytics-url.txt')):
        if os.path.exists(f): h.update(open(f, 'rb').read())
    return h.hexdigest()[:8]
VER = _ver()      # changes whenever the stylesheet or scripts change
C = {'en': dict(S=CPE.SERVICES, A=CPE.AUDIENCES, P=CBE.POSTS), 'he': dict(S=CPH.SERVICES, A=CPH.AUDIENCES, P=CBH.POSTS)}
PATHS = []                                          # (neutral path, priority, lastmod) for the sitemap; every page exists in both languages


def u(lang, path): return T[lang]['pfx'] + path    # '/services/' -> '/he/services/'
def jl(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'
def cap(lang, s): return s[:1].upper() + s[1:] if lang == 'en' else s
def arr(lang): return '&rarr;' if lang == 'en' else '&larr;'


def crumbs(lang, items):
    """items: [(name, neutral path)], last one is the current page. Returns (html, json-ld)."""
    out, ld = [], []
    for i, (n, p) in enumerate(items):
        ld.append({'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': BASE + u(lang, p)})
        out.append(f'<a href="{u(lang, p)}">{esc(n)}</a>' if i < len(items) - 1 else f'<span aria-current="page">{esc(n)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span>/</span>'.join(out) + '</nav>', {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': ld}


import re
# ---------------------------------------------------------------- shared pieces of the 2026 design
WAVE = '<svg class="wave" viewBox="0 0 1440 110" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M0,60 C260,120 520,10 780,46 C1040,82 1240,110 1440,58 L1440,110 L0,110 Z"/></svg>'
WAVE_TOP = WAVE.replace('class="wave"', 'class="wave top"')
TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
_P = {      # line icons (24px grid), drawn with the current text colour on a gradient tile
    'people': '<circle cx="9" cy="8" r="3.2"/><path d="M3 19c.8-3.2 3.2-5 6-5s5.2 1.8 6 5"/><circle cx="17" cy="9" r="2.4"/><path d="M15.5 14.2c2.4.3 4.2 1.9 5 4.8"/>',
    'rocket': '<path d="M12 3c3 2.2 4.6 5.4 4.6 9.2L14 16h-4l-2.6-3.8C7.4 8.4 9 5.2 12 3z"/><circle cx="12" cy="9.5" r="1.6"/><path d="M10 16l-1.5 4M14 16l1.5 4"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    'globe': '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.6 3.6 5.4 3.6 8.5s-1.2 5.9-3.6 8.5c-2.4-2.6-3.6-5.4-3.6-8.5S9.6 6.1 12 3.5z"/>',
    'doc': '<path d="M6 3.5h9l3.5 3.5v13.5H6z"/><path d="M9 11h7M9 14.5h7M9 18h4"/>',
    'window': '<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M3 9h18M8 9v10.5"/>',
    'code': '<path d="M8.5 8L4.5 12l4 4M15.5 8l4 4-4 4M13.5 5.5l-3 13"/>',
    'api': '<path d="M7 8h10M7 12h6"/><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M15 15.5l2 2 3-3"/>',
    'help': '<circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.4a2.5 2.5 0 1 1 3.4 2.3c-.6.3-1 .8-1 1.5v.4M12 17h.01"/>',
    'audit': '<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2M8.5 11l1.8 1.8 3.2-3.4"/>',
    'spark': '<path d="M12 3.5l1.9 4.6 4.6 1.9-4.6 1.9L12 16.5l-1.9-4.6L5.5 10l4.6-1.9z"/><path d="M18.5 15.5l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>',
    'trend': '<path d="M4 17l5-5 3.5 3.5L20 8"/><path d="M15 8h5v5"/>',
    'tool': '<path d="M14.5 6.5a4 4 0 0 0-5.2 5.2L4 17l3 3 5.3-5.3a4 4 0 0 0 5.2-5.2l-2.4 2.4-2.6-.4-.4-2.6z"/>',
    'devices': '<rect x="2.5" y="4.5" width="14" height="10" rx="2"/><path d="M6 18.5h7"/><rect x="15.5" y="9" width="6" height="11" rx="1.6"/>',
}
ICON_FOR = {'documentation-teams': 'people', 'startups': 'rocket', 'teams-short-on-writers': 'clock', 'israeli-tech-companies': 'globe',
            'technical-writing': 'doc', 'documentation-websites': 'window', 'documentation-development': 'code', 'api-developer-documentation': 'api',
            'user-guides-help-content': 'help', 'documentation-audit-strategy': 'audit', 'ai-ready-documentation': 'spark', 'ongoing-documentation-support': 'trend',
            'authoring-tool-support': 'tool', 'madcap-flare-israel': 'tool', 'clickhelp-israel': 'tool', 'document360-israel': 'tool', 'web-and-app-development': 'devices'}
FEATURE = 'web-and-app-development'      # shown as the wide navy card at the end of a services grid


def icon(slug): return f'<span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{_P[ICON_FOR.get(slug, "doc")]}</svg></span>'
def ar(lang): return f'<span aria-hidden="true">{arr(lang)}</span>'
def nolink_arrow(s): return re.sub(r'\s*&[rl]arr;\s*$', '', s)          # some strings end with an arrow; the design adds its own, animated one
def delay(i, step=.08): return f' style="transition-delay:{(i % 4) * step:.2f}s"' if i % 4 else ''


def shead(h2, eyebrow=None, p=None):
    return f'<div class="shead rv">{f"<span class=eyebrow>{eyebrow}</span>" if eyebrow else ""}<h2>{h2}</h2>{f"<p>{p}</p>" if p else ""}</div>'


def phero(inner, cls='', wave=True, narrow=False):
    return f'<section class="phero {cls}"><div class="{"narrow" if narrow else "wrap"}">{inner}</div>{WAVE if wave else ""}</section>'


def faq_html(faq, lang):
    items = ''.join(f'<details class="rv"><summary>{esc(q)}<i aria-hidden="true"></i></summary><p>{esc(a)}</p></details>' for q, a in faq)
    return f'<div class="faq">{items}</div>', {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}


def header(lang, current, path):
    t = T[lang]
    def a(href, text, key): return f'<a href="{u(lang, href)}"' + (' aria-current="page"' if current == key else '') + f'>{text}</a>'
    toggle = f'<a class="lang-toggle" href="{u(t["other"], path)}" hreflang="{t["other"]}" lang="{t["other"]}" title="{t["toggle_title"]}">{t["toggle_label"]}</a>' if path else ''
    return f'''<a class="skip" href="#main">{t['skip']}</a>
<header class="site" id="hdr"><div class="container"><div class="bar">
<a class="logo" href="{u(lang, '/')}" aria-label="{t['logo_aria']}" dir="ltr"><span class="gradient-text">ryt</span>docs</a>
<button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="mainNav">{t['menu']}</button>
<nav class="main" id="mainNav" aria-label="Main">
{a('/services/', t['nav_services'], 'services')}{a('/for/', t['nav_who'], 'for')}{a('/blog/', t['nav_blog'], 'blog')}{a('/about/', t['nav_about'], 'about')}
<a class="nav-cta" href="{u(lang, '/contact/')}"{' aria-current="page"' if current == 'contact' else ''}>{t['nav_contact']}</a>
{toggle}
<label class="theme" title="{t['dark']}"><input type="checkbox" id="themeToggle" aria-label="{t['dark']}"><span class="track"></span><span class="knob" aria-hidden="true"></span></label>
</nav></div></div></header>'''


def footer(lang):
    t = T[lang]; c = C[lang]
    sv = ''.join(f'<a href="{u(lang, "/services/" + s["slug"] + "/")}">{esc(s["short"])}</a>' for s in c['S'])
    au = ''.join(f'<a href="{u(lang, "/for/" + a["slug"] + "/")}">{esc(a["short"])}</a>' for a in c['A'])
    bl = ''.join(f'<a href="{u(lang, "/blog/" + p["slug"] + "/")}">{esc(cap(lang, p["h1"]))}</a>' for p in c['P'][:4])
    return f'''<footer class="site"><div class="container"><div class="cols">
<div><a class="logo" href="{u(lang, '/')}" dir="ltr" aria-label="{t['logo_aria']}"><span class="gradient-text">ryt</span>docs</a><p class="about-f">{t['f_tag']}</p></div>
<div><h3>{t['f_services']}</h3>{sv}</div>
<div><h3>{t['f_who']}</h3>{au}<h3 style="margin-top:1.4rem">{t['f_company']}</h3><a href="{u(lang, '/about/')}">{t['f_about']}</a><a href="{u(lang, '/contact/')}">{t['f_contact']}</a><a href="{u(lang, '/blog/')}">{t['f_blog']}</a></div>
<div><h3>{t['f_latest']}</h3>{bl}</div>
</div><div class="legal"><span>&copy; 2026 rytdocs</span><a href="{u(lang, '/privacy/')}">{t['f_privacy']}</a><a href="{u(lang, '/terms/')}">{t['f_terms']}</a></div></div></footer>'''


def page(lang, path, title, desc, body, current='', ld=None, noindex=False, og_type='website', priority='0.7', full_title=False, lastmod=TODAY, alternates=True, progress=False):
    t = T[lang]
    ttl = title if full_title else f'{title} | rytdocs'
    url = BASE + u(lang, path)
    robots = 'noindex, follow' if noindex else 'index, follow, max-image-preview:large'
    # Homepage: stylesheet inlined so nothing blocks the first paint (PageSpeed flagged it). Other pages keep the cached file.
    css_tag = ('<style>' + open(os.path.join(ROOT, 'assets', 'site.css'), encoding='utf-8').read() + '</style>') if path == '/' else f'<link rel="stylesheet" href="/assets/site.css?v={VER}">'
    font = '/assets/fonts/heebo-hebrew.woff2' if lang == 'he' else '/assets/fonts/jakarta.woff2'
    alt = ''
    if alternates:
        alt = f'<link rel="alternate" hreflang="en" href="{BASE}{path}">\n<link rel="alternate" hreflang="he" href="{BASE}/he{path}">\n<link rel="alternate" hreflang="x-default" href="{BASE}{path}">\n'
    ldt = ''.join(jl(x) for x in (ld or []))
    out = f'''<!DOCTYPE html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{esc(ttl)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
{alt}<meta property="og:site_name" content="rytdocs">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:title" content="{esc(ttl)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="rytdocs: documentation, websites and apps, AI-native">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(ttl)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{OG}">
<meta name="theme-color" content="#0a0f24">
<link rel="icon" href="/favicon.ico" type="image/x-icon">
<link rel="alternate" type="application/atom+xml" title="rytdocs" href="{t['pfx']}/feed.xml">
<link rel="preload" href="{font}" as="font" type="font/woff2" crossorigin>
{css_tag}
<script>document.documentElement.classList.add('js');try{{if((localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'))==='dark')document.documentElement.classList.add('pre-dark')}}catch(e){{}}</script>
<style>html.pre-dark body{{background:#070b1c;color:#d3d8ec}}</style>
{ldt}
</head>
<body>
{'<div class="progress" id="progress" aria-hidden="true"></div>' if progress else ''}{header(lang, current, path if alternates else None)}
<main id="main">
{body}
</main>
{footer(lang)}
<script src="/assets/site.js?v={VER}" defer></script>
<script src="/assets/analytics.js?v={VER}" defer></script>
{cookie_banner(lang)}
</body>
</html>
'''
    if path.endswith('.html'): fs = os.path.join(ROOT, path.strip('/'))
    else:
        base = T[lang]['pfx'].strip('/')
        fs = os.path.join(ROOT, base, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(fs), exist_ok=True); open(fs, 'w', encoding='utf-8').write(out)
    if lang == 'en' and alternates and not noindex: PATHS.append((path, priority, lastmod))


def contact_form(lang, cls=''):
    t = T[lang]
    return f'''<form class="contact-form {cls}" action="{FORM}" method="POST" data-sending="{esc(t['form_sending'])}" data-ok="{esc(t['form_ok'])}" data-err="{esc(t['form_err'])}">
<input type="hidden" name="_subject" value="rytdocs website enquiry ({lang})">
<div class="form-group"><label for="name">{t['form_name']}</label><input type="text" id="name" name="name" autocomplete="name" required></div>
<div class="form-group"><label for="email">{t['form_email']}</label><input type="email" id="email" name="email" autocomplete="email" required dir="ltr"></div>
<div class="form-group"><label for="company">{t['form_company']} <span style="opacity:.7">{t['form_optional']}</span></label><input type="text" id="company" name="company" autocomplete="organization"></div>
<div class="form-group"><label for="message">{t['form_message']}</label><textarea id="message" name="message" required placeholder="{esc(t['form_ph'])}"></textarea></div>
<div class="hp" aria-hidden="true"><label>Leave this empty <input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
{turnstile_widget()}
<button type="submit" class="btn">{t['form_send']}</button>
<div class="form-status" role="status" aria-live="polite"></div>
<p class="form-note">{t['form_note'].format(privacy=u(lang, '/privacy/'))}</p>
</form>'''


def cookie_banner(lang):
    t = T[lang]
    return (f'<div class="cookie-banner" id="cookieBanner" hidden role="region" aria-label="{esc(t["cookie_text"])}">'
            f'<p>{esc(t["cookie_text"])} <a href="{u(lang, "/privacy/")}">{esc(t["cookie_more"])}</a></p>'
            f'<div class="cb-actions"><button type="button" data-cookie="no">{esc(t["cookie_reject"])}</button>'
            f'<button type="button" class="primary" data-cookie="yes">{esc(t["cookie_accept"])}</button></div></div>')

def turnstile_widget():
    if not TURNSTILE_SITE_KEY: return ''
    return f'<div class="ts-box" data-sitekey="{esc(TURNSTILE_SITE_KEY)}"></div>'


def band(lang, h=None, p=None, b=None):
    t = T[lang]
    return f'<div class="band rv"><h2>{esc(h or t["cta_band_h"])}</h2><p>{esc(p or t["cta_band_p"])}</p><a class="btn" href="{u(lang, "/contact/")}">{esc(b or t["cta_band_b"])}</a></div>'


def checks(items): return '<ul class="checks">' + ''.join(f'<li>{esc(i)}</li>' for i in items) + '</ul>'


def cards(lang, items, base, feature=False, hl='h3'):
    """Icon cards linking to services or audiences. feature=True turns the websites-and-apps card into the wide navy one at the end."""
    t = T[lang]; out = []; feat = ''
    for i, x in enumerate(items):
        href = u(lang, base + x['slug'] + '/')
        if feature and x['slug'] == FEATURE:
            feat = f'<a class="card feature rv" href="{href}"><div class="fx">{icon(x["slug"])}<div><{hl}>{esc(x["short"])}</{hl}><p>{esc(x["card"])}</p></div></div><span class="more">{t["learn_more"]} {ar(lang)}</span></a>'
            continue
        out.append(f'<a class="card rv" href="{href}"{delay(i)}>{icon(x["slug"])}<{hl}>{esc(x["short"])}</{hl}><p>{esc(x["card"])}</p><span class="more">{t["learn_more"]} {ar(lang)}</span></a>')
    n = len(out)
    cls = ' four' if n == 4 and base == '/for/' and not feature else (' two' if n == 2 or n == 4 else '')
    return f'<div class="grid{cls}">' + ''.join(out) + feat + '</div>'


def mid_cta(lang, body):
    """Puts a short free-review offer before the third section of an article, where most readers still are."""
    t = T[lang]; parts = body.split('<h2>')
    if len(parts) < 4: return body
    box = f'<div class="callout"><strong>{esc(t["mid_cta_h"])}.</strong> {esc(t["mid_cta_t"])} <a href="{u(lang, "/contact/")}">{esc(t["mid_cta_b"])} {ar(lang)}</a></div>\n\n'
    return '<h2>'.join(parts[:3]) + box + '<h2>' + '<h2>'.join(parts[3:])


def post_card(lang, p, i=0, desc=True, hl='h3'):
    t = T[lang]
    return (f'<a class="post rv" href="{u(lang, "/blog/" + p["slug"] + "/")}"{delay(i)}><span class="top"></span><div class="pb">'
            f'<span class="tag">{t["guide"]} &middot; <bdi>{p["mins"]}</bdi> {t["min_read"]}</span><{hl}>{esc(p["title"])}</{hl}>'
            + (f'<p>{esc(p["desc"])}</p>' if desc else '') + f'<span class="more">{t["read"]} {ar(lang)}</span></div></a>')


def steps(lst):
    n = len(lst)
    lis = ''.join(f'<li class="rv"{delay(i, .1)}><span class="num">{i + 1}</span><strong>{a}</strong><span>{b}</span></li>' for i, (a, b) in enumerate(lst))
    return f'<div class="steps" style="--n:{n}"><span class="track" aria-hidden="true"><i></i></span><ol>{lis}</ol></div>'


GUIDES = {'technical-writing': ['what-does-a-technical-writer-do', 'types-of-software-documentation'],
          'documentation-websites': ['docs-as-code-or-help-center', 'choosing-a-documentation-platform'],
          'documentation-development': ['automation-for-documentation-teams', 'in-house-outsourced-and-ai'],
          'api-developer-documentation': ['types-of-software-documentation', 'docs-as-code-or-help-center'],
          'user-guides-help-content': ['end-user-documentation-checklist', 'types-of-software-documentation'],
          'documentation-audit-strategy': ['end-user-documentation-checklist', 'in-house-outsourced-and-ai'],
          'ai-ready-documentation': ['make-documentation-ready-for-ai', 'automation-for-documentation-teams'],
          'ongoing-documentation-support': ['what-does-a-technical-writer-do', 'in-house-outsourced-and-ai'],
          'authoring-tool-support': ['choosing-a-documentation-platform', 'docs-as-code-or-help-center'],
          'web-and-app-development': ['make-documentation-ready-for-ai', 'choosing-a-documentation-platform']}


def guides_block(lang, slug):
    t = T[lang]; by = {p['slug']: p for p in C[lang]['P']}
    items = [by[g] for g in GUIDES.get(slug, []) if g in by]
    if not items: return ''
    cards_ = ''.join(post_card(lang, p, i) for i, p in enumerate(items))
    return f'<section class="block"><div class="container">{shead(t["more_guides"], t["nav_blog"])}<div class="grid two">{cards_}</div></div></section>\n'


def org(lang):
    c = C[lang]; t = T[lang]
    return {'@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'rytdocs', 'url': BASE + u(lang, '/'), 'image': OG, 'logo': BASE + '/logo.png', 'inLanguage': lang,
            'description': t['home_desc'], 'founder': {'@type': 'Person', 'name': 'Yaacov Teller'}, 'areaServed': ['Israel', 'Worldwide'],
            'knowsAbout': ['Technical writing', 'Software documentation', 'API documentation', 'Documentation websites', 'Documentation tooling and automation', 'MadCap Flare', 'Document360', 'ClickHelp', 'AI-ready documentation', 'Web and app development'],
            'makesOffer': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['title'], 'url': BASE + u(lang, f'/services/{s["slug"]}/')}} for s in c['S']]}


def home_hero(lang):
    t = T[lang]
    ticks = ''.join(f'<li>{TICK}{x}</li>' for x in t['ticks'])
    c1, c2, c3 = t['chips']
    return f'''<section class="hero"><div class="wrap hgrid">
<div>
<span class="eyebrow">{t['eyebrow']}</span>
<h1>{t['h1']}</h1>
<p class="lead">{t['lead']}</p>
<div class="hbtns"><a class="btn" href="#contact">{t['cta_plan']}</a><a class="btn glass" href="#services">{t['svc_t']}</a></div>
<ul class="ticks">{ticks}</ul>
</div>
<div class="mock" aria-hidden="true">
<div class="win" dir="ltr">
<div class="wbar"><i></i><i></i><i></i><span>docs.yourproduct.com/getting-started</span></div>
<div class="wbody">
<div class="side"><b>Docs</b><span class="on">Getting started</span><span>Guides</span><span>API reference</span><span>Release notes</span><b>Help</b><span>FAQ</span><span>Troubleshooting</span></div>
<div class="doc">
<div class="h4">Getting started</div>
<div class="ln" style="width:92%;animation-delay:.3s"></div><div class="ln" style="width:78%;animation-delay:.45s"></div><div class="ln" style="width:85%;animation-delay:.6s"></div>
<div class="code"><span class="c"># Install and sign in</span>
<span class="k">npm</span> install @yourproduct/cli
<span class="k">yourproduct</span> login <span class="s">--team</span> acme<span class="cursor"></span></div>
<div class="call">{TICK}Every step tested in the product</div>
<div class="ln" style="width:70%;animation-delay:.75s"></div><div class="ln" style="width:58%;animation-delay:.9s"></div>
</div></div></div>
<div class="chip c1"><i></i>{c1}</div><div class="chip c2"><i></i>{c2}</div><div class="chip c3"><i></i>{c3}</div>
</div>
</div>{WAVE}</section>'''


def contact_band(lang):
    t = T[lang]
    return f'''<section class="contact-band" id="contact">{WAVE_TOP}<div class="wrap split">
<div class="rv"><span class="eyebrow">{t['nav_contact']}</span><h2>{t['contact_t']}</h2><p>{t['contact_s']}</p>{steps(t['contact_steps'])}</div>
<div class="rv">{contact_form(lang)}</div>
</div></section>'''


def build_lang(lang):
    t = T[lang]; c = C[lang]; SERV = {s['slug']: s for s in c['S']}
    cr = lambda items: crumbs(lang, [(t['home'], '/')] + items)
    main_svc = [x for x in c['S'] if not x.get('tool')]
    # ---------------- home
    posts = ''.join(post_card(lang, p, i) for i, p in enumerate(c['P'][:3]))
    fh, fld = faq_html(t['faq'], lang)
    tv = ''.join(f'<div class="g av" style="{pos}"><b style="background:{bg}" dir="ltr">{ini}</b><span>{a}<small>{b}</small></span></div>'
                 for (a, b), ini, bg, pos in zip(t['team_vis'], ('DW', 'ry', 'PR'),
                                                ('linear-gradient(135deg,#f59e0b,#db2777)', 'linear-gradient(135deg,#db2777,#7c3aed)', 'linear-gradient(135deg,#7c3aed,#2563eb)'),
                                                ('inset-inline-start:8%;top:12%', 'inset-inline-end:7%;top:38%', 'inset-inline-start:14%;bottom:12%')))
    pipe = ''.join(f'<div class="pstep"><span class="dot">{i + 1}</span><span>{a}<small>{b}</small></span></div>' for i, (a, b) in enumerate(t['pipe']))
    v1, v2, v3 = t['build_vis']
    body = f'''{home_hero(lang)}
<section class="block" id="who"><div class="container">{shead(t['who_h'], t['who_t'], t['who_s'])}{cards(lang, c['A'], '/for/')}</div></section>
<section class="block alt" id="process"><div class="container">{shead(t['proc_t'], t['proc_e'], t['proc_s'])}{steps(t['proc'])}</div></section>
<section class="block" id="services"><div class="container">{shead(t['svc_h'], t['svc_t'], t['svc_s'])}{cards(lang, main_svc, '/services/', feature=True)}</div></section>
<section class="block alt" id="teams"><div class="container split">
<div class="vis rv" aria-hidden="true">{tv}</div>
<div class="rv"><span class="eyebrow">{t['teams_t']}</span><h2>{t['teams_h']}</h2><p>{t['teams_p']}</p><a class="more textlink" href="{u(lang, '/for/documentation-teams/')}">{nolink_arrow(t['teams_link'])} {ar(lang)}</a></div>
</div></section>
<section class="block navy-sec" id="ai"><div class="container split rev">
<div class="vis rv pipeline" aria-hidden="true"><div class="pipe">{pipe}</div></div>
<div class="rv"><span class="eyebrow">{t['ai_t']}</span><h2>{t['ai_h']}</h2><p>{t['ai_p']}</p>{checks(t['ai_b'])}<a class="more" href="{u(lang, '/services/ai-ready-documentation/')}">{nolink_arrow(t['ai_link'])} {ar(lang)}</a></div>
</div></section>
<section class="block" id="build"><div class="container split">
<div class="vis rv" aria-hidden="true">
<div class="g" style="inset-inline-start:8%;top:10%;width:58%;height:46%;padding:14px"><b>{v1}</b><div style="margin-top:12px;display:grid;gap:8px"><div class="ln" style="width:90%"></div><div class="ln" style="width:70%"></div><div class="ln" style="width:80%"></div></div></div>
<div class="g" style="inset-inline-end:8%;top:28%;width:48%;height:44%;padding:14px"><b>{v2}</b><div style="margin-top:12px;height:46%;border-radius:10px;background:linear-gradient(120deg,rgba(251,191,36,.5),rgba(236,72,153,.5),rgba(139,92,246,.5))"></div></div>
<div class="g" style="inset-inline-start:22%;bottom:8%;width:26%;height:40%;padding:12px;border-radius:22px"><b>{v3}</b><div style="margin-top:10px;display:grid;gap:6px"><div class="ln" style="width:80%"></div><div class="ln" style="width:60%"></div></div></div>
</div>
<div class="rv"><span class="eyebrow">{t['build_e']}</span><h2>{t['build_h']}</h2><p>{t['build_p']}</p><a class="more textlink" href="{u(lang, '/services/web-and-app-development/')}">{nolink_arrow(t['build_link'])} {ar(lang)}</a></div>
</div></section>
<section class="block alt" id="blog"><div class="container">{shead(t['blog_h'], t['blog_t'], t['blog_s2'])}<div class="grid">{posts}</div>
<div class="center"><a class="btn line" href="{u(lang, '/blog/')}">{t['all_articles']}</a></div></div></section>
<section class="block" id="faq"><div class="container">{shead(t['faq_h'], t['faq_t'])}{fh}</div></section>
{contact_band(lang)}'''
    site = {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'rytdocs', 'url': BASE + u(lang, '/'), 'inLanguage': lang}
    page(lang, '/', t['home_title'], t['home_desc'], body, ld=[org(lang), site, fld], priority='1.0', full_title=True)

    # ---------------- services
    crh, crld = cr([(t['nav_services'], '/services/')])
    body = f'''{phero(f'{crh}<h1>{t["svc_idx_h1"]}</h1><p class="lead">{t["svc_idx_lead"]}</p>')}
<section class="block"><div class="container">{cards(lang, main_svc, '/services/', feature=True, hl='h2')}{band(lang)}</div></section>'''
    page(lang, '/services/', t['svc_idx_title'], t['svc_idx_desc'], body, current='services', ld=[crld], priority='0.9')
    for s in c['S']:
        crh, crld = cr([(t['nav_services'], '/services/'), (s['short'], f'/services/{s["slug"]}/')])
        fh, fld = faq_html(s['faq'], lang)
        rel = cards(lang, [SERV[r] for r in s['related']], '/services/')
        svc = {'@context': 'https://schema.org', '@type': 'Service', 'name': s['title'], 'description': s['desc'], 'url': BASE + u(lang, f'/services/{s["slug"]}/'), 'serviceType': s['kw'], 'inLanguage': lang,
               'provider': {'@type': 'ProfessionalService', 'name': 'rytdocs', 'url': BASE + '/'}, 'areaServed': ['Israel', 'Worldwide']}
        body = f'''{phero(f'{crh}<h1>{esc(s["h1"])}</h1><p class="lead">{esc(s["lead"])}</p><a class="btn" href="{u(lang, "/contact/")}">{t["cta_discuss"]}</a>')}
<section class="block"><div class="container"><div class="grid two duo">
<div class="prose-card rv"><h2 class="title">{t['included']}</h2>{checks(s['includes'])}</div>
<div class="prose-card rv"{delay(1)}><h2 class="title">{t['who_for']}</h2><p class="who-p">{esc(s['who'])}</p></div>
</div></div></section>
<section class="block alt"><div class="container">{shead(t['how_works'], t['proc_e'])}{steps(t['steps'])}</div></section>
<section class="block"><div class="container">{shead(t['questions'])}{fh}</div></section>
<section class="block alt"><div class="container">{shead(t['related'], t['nav_services'])}{rel}</div></section>
{guides_block(lang, s['slug'])}<div class="container">{band(lang)}</div>'''
        page(lang, f'/services/{s["slug"]}/', s['title'], s['desc'], body, current='services', ld=[crld, svc, fld], priority='0.8')

    # ---------------- audiences
    crh, crld = cr([(t['nav_who'], '/for/')])
    body = f'''{phero(f'{crh}<h1>{t["for_idx_h1"]}</h1><p class="lead">{t["for_idx_lead"]}</p>')}
<section class="block"><div class="container">{cards(lang, c['A'], '/for/', hl='h2').replace('class="grid four"', 'class="grid two"')}{band(lang)}</div></section>'''
    page(lang, '/for/', t['for_idx_title'], t['for_idx_desc'], body, current='for', ld=[crld], priority='0.8')
    for a in c['A']:
        crh, crld = cr([(t['nav_who'], '/for/'), (a['short'], f'/for/{a["slug"]}/')])
        fh, fld = faq_html(a['faq'], lang)
        secs = ''.join(f'<div class="prose-card rv"{delay(i)}><h2 class="title">{esc(h)}</h2>{checks(items)}</div>' for i, (h, items) in enumerate(a['sections']))
        rel = cards(lang, [SERV[r] for r in a['related']], '/services/')
        body = f'''{phero(f'{crh}<h1>{esc(a["h1"])}</h1><p class="lead">{esc(a["lead"])}</p><a class="btn" href="{u(lang, "/contact/")}">{t["for_cta"]}</a>')}
<section class="block"><div class="container"><div class="grid two duo">{secs}</div></div></section>
<section class="block alt"><div class="container">{shead(t['fit'], t['nav_services'])}{rel}</div></section>
<section class="block"><div class="container">{shead(t['questions'])}{fh}</div></section>
<div class="container">{band(lang)}</div>'''
        page(lang, f'/for/{a["slug"]}/', a['title'], a['desc'], body, current='for', ld=[crld, fld], priority='0.8')

    # ---------------- blog
    crh, crld = cr([(t['nav_blog'], '/blog/')])
    items = ''.join(post_card(lang, p, i, hl='h2') for i, p in enumerate(c['P']))
    body = f'''{phero(f'{crh}<h1>{t["blog_idx_h1"]}</h1><p class="lead">{t["blog_idx_lead"]}</p>')}
<section class="block"><div class="container"><div class="grid">{items}</div>{band(lang)}</div></section>'''
    page(lang, '/blog/', t['blog_idx_title'], t['blog_idx_desc'], body, current='blog', ld=[crld], priority='0.8')
    for p in c['P']:
        h1 = cap(lang, p['h1'])
        crh, crld = cr([(t['nav_blog'], '/blog/'), (h1, f'/blog/{p["slug"]}/')])
        art = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['title'], 'description': p['desc'], 'datePublished': p['date'], 'dateModified': p['date'], 'inLanguage': lang,
               'author': {'@type': 'Organization', 'name': 'rytdocs', 'url': BASE + '/'}, 'publisher': {'@type': 'Organization', 'name': 'rytdocs', 'url': BASE + '/'},
               'mainEntityOfPage': BASE + u(lang, f'/blog/{p["slug"]}/'), 'image': OG, 'keywords': p['kw']}
        more = ''.join(post_card(lang, q, i, desc=False) for i, q in enumerate([q for q in c['P'] if q['slug'] != p['slug']][:3]))
        hero = f'{crh}<h1>{esc(h1)}</h1><p class="meta"><span>{t["guide"]}</span><span>{t["by"]} <bdi>rytdocs</bdi></span><span><bdi>{p["mins"]}</bdi> {t["min_read"]}</span></p>'
        body = f'''<article>{phero(hero, narrow=True)}
<div class="narrow prose">{mid_cta(lang, p['body'])}</div></article>
<section class="block alt"><div class="container">{shead(t['more_guides'], t['nav_blog'])}<div class="grid">{more}</div></div></section>
<div class="container">{band(lang)}</div>'''
        page(lang, f'/blog/{p["slug"]}/', p['seo'], p['desc'], body, current='blog', ld=[crld, art], og_type='article', priority='0.7', lastmod=p['date'], progress=True)

    # ---------------- about, contact, legal
    crh, crld = cr([(t['nav_about'], '/about/')])
    bul = ''.join(f'<li>{b}</li>' for b in t['about_bul'])
    body = f'''{phero(f'{crh}<h1>{t["about_h1"]}</h1><p class="lead">{t["about_lead"]}</p>', narrow=True)}
<section class="block about"><div class="narrow prose"><p>{t['about_p']}</p><h2>{t['about_how']}</h2><ul>{bul}</ul>
<h2>{t['about_tools']}</h2><p>{t['about_tools_p']}</p><h2>{t['about_where']}</h2><p>{t['about_where_p']}</p></div>
<div class="container">{band(lang, t['about_band_h'], t['about_band_p'], t['about_band_b'])}</div></section>'''
    page(lang, '/about/', t['about_title'], t['about_desc'], body, current='about', ld=[crld, {'@context': 'https://schema.org', '@type': 'AboutPage', 'name': t['about_h1'], 'url': BASE + u(lang, '/about/'), 'inLanguage': lang}], priority='0.6', full_title=True)

    crh, crld = cr([(t['nav_contact'], '/contact/')])
    inner = f'''<div class="split contact-split"><div>{crh}<h1>{t['contact_h1']}</h1><p class="lead">{t['contact_lead']}</p>{steps(t['contact_steps'])}</div>
<div>{contact_form(lang)}</div></div>'''
    body = phero(inner, cls='contact-page', wave=False)
    page(lang, '/contact/', t['contact_title'], t['contact_desc'], body, current='contact', ld=[crld, {'@context': 'https://schema.org', '@type': 'ContactPage', 'name': t['contact_h1'], 'url': BASE + u(lang, '/contact/'), 'inLanguage': lang}], priority='0.6')

    crh, crld = cr([(t['f_privacy'], '/privacy/')])
    body = f'''{phero(f'{crh}<h1>{t["priv_h1"]}</h1><p class="meta"><span>{t["priv_updated"]}</span></p>', narrow=True)}<div class="narrow prose legal">{t['priv_body'].format(contact=u(lang, '/contact/'))}</div>'''
    page(lang, '/privacy/', t['priv_title'], t['priv_desc'], body, ld=[crld], priority='0.3')
    crh, crld = cr([(t['f_terms'], '/terms/')])
    body = f'''{phero(f'{crh}<h1>{t["terms_h1"]}</h1><p class="meta"><span>{t["updated"]}</span></p>', narrow=True)}<div class="narrow prose legal">{t['terms_body'].format(contact=u(lang, '/contact/'))}</div>'''
    page(lang, '/terms/', t['terms_title'], t['terms_desc'], body, ld=[crld], priority='0.3')


def not_found():
    e, h = T['en'], T['he']
    inner = f'''<div class="nf-code" aria-hidden="true">404</div><h1>{e['nf_h1']}</h1>
<p class="lead">{e['nf_p']}</p><a class="btn" href="/">{e['nf_btn']}</a>
<p class="nf-links"><a href="/services/">{e['nav_services']}</a> &middot; <a href="/blog/">{e['nav_blog']}</a> &middot; <a href="/contact/">{e['nav_contact']}</a></p>
<div class="nf-he" dir="rtl" lang="he"><h2>{h['nf_h1']}</h2><p class="lead">{h['nf_p']}</p><a class="btn" href="/he/">{h['nf_btn']}</a></div>'''
    page('en', '/404.html', 'Page not found', 'This page could not be found.', phero(inner, cls='center nf', wave=False), noindex=True, alternates=False)


def extras():
    def entry(loc, path, pr, lm):
        # order follows the sitemap standard: loc, lastmod, priority, then the language alternates; one item per line so it is readable
        alts = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>\n' % (h, BASE, pp) for h, pp in (('en', path), ('he', '/he' + path), ('x-default', path)))
        return '  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <priority>%s</priority>\n%s  </url>\n' % (loc, lm, pr, alts)
    urls = ''.join(entry(BASE + p, p, pr, lm) + entry(BASE + '/he' + p, p, pr, lm) for p, pr, lm in PATHS)
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n')
    for lang in ('en', 'he'):                    # Atom feeds of the guides, one per language
        t = T[lang]; c = C[lang]
        entries = ''.join(f'<entry><title>{esc(p["title"])}</title><link href="{BASE}{u(lang, "/blog/" + p["slug"] + "/")}"/><id>{BASE}{u(lang, "/blog/" + p["slug"] + "/")}</id><updated>{p["date"]}T00:00:00Z</updated><summary>{esc(p["desc"])}</summary></entry>\n' for p in c['P'])
        fs = os.path.join(ROOT, t['pfx'].strip('/'), 'feed.xml'); os.makedirs(os.path.dirname(fs), exist_ok=True)
        open(fs, 'w', encoding='utf-8').write(f'<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="{lang}"><title>rytdocs</title><link href="{BASE}{u(lang, "/blog/")}"/><link rel="self" href="{BASE}{u(lang, "/feed.xml")}"/><id>{BASE}{u(lang, "/")}</id><updated>{TODAY}T00:00:00Z</updated>\n{entries}</feed>\n')
    au = os.path.join(H, 'analytics-url.txt')      # the Google Apps Script address (not a secret: it is visible in the published script); no file = no counter
    url = open(au, encoding='utf-8').read().strip() if os.path.exists(au) else ''
    tpl = open(os.path.join(H, 'analytics.template.js'), encoding='utf-8').read()
    os.makedirs(os.path.join(ROOT, 'assets'), exist_ok=True)
    open(os.path.join(ROOT, 'assets', 'analytics.js'), 'w', encoding='utf-8').write(tpl.replace('__URL__', url))
    open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
    L = ['# rytdocs', '', '> rytdocs is an AI-native documentation and development practice run by Yaacov Teller. End-to-end documentation for software companies, startups and documentation teams: user guides, help centers, API docs, documentation tooling and websites, AI-ready documentation, and custom websites and apps. AI speeds up the work and human experts verify it. We work alongside documentation teams, not instead of them. Our documentation work is in English; this website is also available in Hebrew.', '']
    for lang, name in (('en', 'English'), ('he', 'Hebrew (עברית)')):
        c = C[lang]
        L += [f'## Services ({name})'] + [f'- [{s["title"]}]({BASE}{u(lang, "/services/" + s["slug"] + "/")}): {s["desc"]}' for s in c['S']]
        L += ['', f'## Who it is for ({name})'] + [f'- [{a["title"]}]({BASE}{u(lang, "/for/" + a["slug"] + "/")}): {a["desc"]}' for a in c['A']]
        L += ['', f'## Articles ({name})'] + [f'- [{p["title"]}]({BASE}{u(lang, "/blog/" + p["slug"] + "/")}): {p["desc"]}' for p in c['P']] + ['']
    L += ['## Contact', f'- [Contact form (English)]({BASE}/contact/)', f'- [טופס יצירת קשר (עברית)]({BASE}/he/contact/)', f'- [About]({BASE}/about/)', '']
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(L))


def clean():
    for d in ('services', 'for', 'blog', 'about', 'contact', 'privacy', 'terms', 'he'):
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)


if __name__ == '__main__':
    clean(); build_lang('en'); build_lang('he'); not_found(); extras()
    print(len(PATHS), 'pages per language,', len(PATHS) * 2, 'URLs in the sitemap')
