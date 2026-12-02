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


def faq_html(faq, lang):
    items = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)
    return f'<div class="faq">{items}</div>', {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang, 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}


def header(lang, current, path):
    t = T[lang]
    def a(href, text, key): return f'<a href="{u(lang, href)}"' + (' aria-current="page"' if current == key else '') + f'>{text}</a>'
    toggle = f'<a class="lang-toggle" href="{u(t["other"], path)}" hreflang="{t["other"]}" lang="{t["other"]}" title="{t["toggle_title"]}">{t["toggle_label"]}</a>' if path else ''
    return f'''<a class="skip" href="#main">{t['skip']}</a>
<header class="site"><div class="container"><div class="bar">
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
    sv = ''.join(f'<a href="{u(lang, "/services/" + s["slug"] + "/")}">{esc(s["short"])}</a>' for s in c['S'] if not s.get('tool'))
    au = ''.join(f'<a href="{u(lang, "/for/" + a["slug"] + "/")}">{esc(a["short"])}</a>' for a in c['A'])
    bl = ''.join(f'<a href="{u(lang, "/blog/" + p["slug"] + "/")}">{esc(cap(lang, p["h1"]))}</a>' for p in c['P'][:4])
    return f'''<footer class="site"><div class="container"><div class="cols">
<div><h3>{t['f_services']}</h3>{sv}</div>
<div><h3>{t['f_who']}</h3>{au}<h3 style="margin-top:1rem">{t['f_company']}</h3><a href="{u(lang, '/about/')}">{t['f_about']}</a><a href="{u(lang, '/contact/')}">{t['f_contact']}</a><a href="{u(lang, '/blog/')}">{t['f_blog']}</a></div>
<div><h3>{t['f_latest']}</h3>{bl}</div>
</div><div class="legal">&copy; 2026 rytdocs &middot; <a style="display:inline" href="{u(lang, '/privacy/')}">{t['f_privacy']}</a> &middot; <a style="display:inline" href="{u(lang, '/terms/')}">{t['f_terms']}</a></div></div></footer>'''


def page(lang, path, title, desc, body, current='', ld=None, noindex=False, og_type='website', priority='0.7', full_title=False, lastmod=TODAY, alternates=True):
    t = T[lang]
    ttl = title if full_title else f'{title} | rytdocs'
    url = BASE + u(lang, path)
    robots = 'noindex, follow' if noindex else 'index, follow, max-image-preview:large'
    # Homepage: stylesheet inlined so nothing blocks the first paint (PageSpeed flagged it). Other pages keep the cached file.
    css_tag = ('<style>' + open(os.path.join(ROOT, 'assets', 'site.css'), encoding='utf-8').read() + '</style>') if path == '/' else f'<link rel="stylesheet" href="/assets/site.css?v={VER}">'
    alt = ''
    if alternates:
        alt = f'<link rel="alternate" hreflang="en" href="{BASE}{path}">\n<link rel="alternate" hreflang="he" href="{BASE}/he{path}">\n<link rel="alternate" hreflang="x-default" href="{BASE}{path}">\n'
    ldt = ''.join(jl(x) for x in (ld or []))
    out = f'''<!DOCTYPE html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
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
<meta name="theme-color" content="#7c3aed">
<link rel="icon" href="/favicon.ico" type="image/x-icon">
<link rel="alternate" type="application/atom+xml" title="rytdocs" href="{t['pfx']}/feed.xml">
{css_tag}
<script>try{{if((localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'))==='dark')document.documentElement.className='pre-dark'}}catch(e){{}}</script>
<style>html.pre-dark body{{background:#0f172a;color:#e2e8f0}}</style>
{ldt}
</head>
<body>
{header(lang, current, path if alternates else None)}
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


def contact_form(lang):
    t = T[lang]
    return f'''<form class="contact-form" action="{FORM}" method="POST" data-sending="{esc(t['form_sending'])}" data-ok="{esc(t['form_ok'])}" data-err="{esc(t['form_err'])}">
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
    return f'<div class="band"><h2>{esc(h or t["cta_band_h"])}</h2><p>{esc(p or t["cta_band_p"])}</p><a class="btn" href="{u(lang, "/contact/")}">{esc(b or t["cta_band_b"])}</a></div>'


def checks(items): return '<ul class="checks">' + ''.join(f'<li>{esc(i)}</li>' for i in items) + '</ul>'


def cards(lang, items, base):
    t = T[lang]
    return f'<div class="grid{" four" if len(items) == 4 else ""}">' + ''.join(f'<a class="card" href="{u(lang, base + i["slug"] + "/")}"><h3>{esc(i["short"])}</h3><p>{esc(i["card"])}</p><span class="more">{t["learn_more"]} {arr(lang)}</span></a>' for i in items) + '</div>'


def steps(lst): return '<ol class="steps">' + ''.join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a, b in lst) + '</ol>'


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
    cards_ = ''.join(f'<a class="card" href="{u(lang, "/blog/" + p["slug"] + "/")}"><h3>{esc(p["title"])}</h3><span class="more">{t["read"]} {arr(lang)}</span></a>' for p in items)
    return f'<section class="block"><div class="container"><h2 class="title centered">{t["more_guides"]}</h2><div class="grid">{cards_}</div></div></section>\n'


def org(lang):
    c = C[lang]; t = T[lang]
    return {'@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'rytdocs', 'url': BASE + u(lang, '/'), 'image': OG, 'logo': BASE + '/logo.png', 'inLanguage': lang,
            'description': t['home_desc'], 'founder': {'@type': 'Person', 'name': 'Yaacov Teller'}, 'areaServed': ['Israel', 'Worldwide'],
            'knowsAbout': ['Technical writing', 'Software documentation', 'API documentation', 'Documentation websites', 'Documentation tooling and automation', 'MadCap Flare', 'Document360', 'ClickHelp', 'AI-ready documentation', 'Web and app development'],
            'makesOffer': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['title'], 'url': BASE + u(lang, f'/services/{s["slug"]}/')}} for s in c['S']]}


def build_lang(lang):
    t = T[lang]; c = C[lang]; SERV = {s['slug']: s for s in c['S']}
    cr = lambda items: crumbs(lang, [(t['home'], '/')] + items)
    # ---------------- home
    posts = ''.join(f'<a class="card" href="{u(lang, "/blog/" + p["slug"] + "/")}"><div class="tag">{t["guide"]} &middot; <bdi>{p["mins"]}</bdi> {t["min_read"]}</div><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{t["read"]} {arr(lang)}</span></a>' for p in c['P'][:3])
    fh, fld = faq_html(t['faq'], lang)
    body = f'''<section class="hero"><div class="container">
<span class="eyebrow">{t['eyebrow']}</span>
<h1>{t['h1']}</h1>
<p class="lead">{t['lead']}</p>
<a class="btn" href="#contact">{t['cta_plan']}</a>
</div></section>
<section class="block" id="who"><div class="container"><h2 class="title centered">{t['who_t']}</h2><p class="subtitle centered">{t['who_s']}</p>{cards(lang, c['A'], '/for/')}</div></section>
<section class="block alt" id="process"><div class="container"><h2 class="title centered">{t['proc_t']}</h2><p class="subtitle centered">{t['proc_s']}</p>{steps(t['proc'])}</div></section>
<section class="block" id="services"><div class="container"><h2 class="title centered">{t['svc_t']}</h2><p class="subtitle centered">{t['svc_s']}</p>{cards(lang, [x for x in c['S'] if not x.get('tool')], '/services/')}</div></section>
<section class="block alt" id="teams"><div class="container narrow"><h2 class="title">{t['teams_t']}</h2><p>{t['teams_p']}</p><a class="textlink" href="{u(lang, '/for/documentation-teams/')}">{t['teams_link']}</a></div></section>
<section class="block" id="ai"><div class="container narrow"><h2 class="title">{t['ai_t']}</h2><p>{t['ai_p']}</p>{checks(t['ai_b'])}<a class="textlink" href="{u(lang, '/services/ai-ready-documentation/')}">{t['ai_link']}</a></div></section>
<section class="block alt" id="build"><div class="container narrow"><h2 class="title">{t['build_t']}</h2><p>{t['build_p']}</p><a class="textlink" href="{u(lang, '/services/web-and-app-development/')}">{t['build_link']}</a></div></section>
<section class="block" id="blog"><div class="container"><h2 class="title centered">{t['blog_t']}</h2><p class="subtitle centered">{t['blog_s']}</p><div class="grid">{posts}</div>
<p class="centered" style="margin-top:1.4rem"><a href="{u(lang, '/blog/')}">{t['all_articles']} {arr(lang)}</a></p></div></section>
<section class="block alt" id="faq"><div class="container narrow"><h2 class="title">{t['faq_t']}</h2>{fh}</div></section>
<section class="block" id="contact"><div class="container"><h2 class="title centered">{t['contact_t']}</h2><p class="subtitle centered">{t['contact_s']}</p>{contact_form(lang)}</div></section>'''
    site = {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'rytdocs', 'url': BASE + u(lang, '/'), 'inLanguage': lang}
    page(lang, '/', t['home_title'], t['home_desc'], body, ld=[org(lang), site, fld], priority='1.0', full_title=True)

    # ---------------- services
    crh, crld = cr([(t['nav_services'], '/services/')])
    body = f'''<div class="container page-hero">{crh}<h1>{t['svc_idx_h1']}</h1><p class="lead">{t['svc_idx_lead']}</p></div>
<section class="block"><div class="container">{cards(lang, [x for x in c['S'] if not x.get('tool')], '/services/')}{band(lang)}</div></section>'''
    page(lang, '/services/', t['svc_idx_title'], t['svc_idx_desc'], body, current='services', ld=[crld], priority='0.9')
    for s in c['S']:
        crh, crld = cr([(t['nav_services'], '/services/'), (s['short'], f'/services/{s["slug"]}/')])
        fh, fld = faq_html(s['faq'], lang)
        rel = cards(lang, [SERV[r] for r in s['related']], '/services/')
        svc = {'@context': 'https://schema.org', '@type': 'Service', 'name': s['title'], 'description': s['desc'], 'url': BASE + u(lang, f'/services/{s["slug"]}/'), 'serviceType': s['kw'], 'inLanguage': lang,
               'provider': {'@type': 'ProfessionalService', 'name': 'rytdocs', 'url': BASE + '/'}, 'areaServed': ['Israel', 'Worldwide']}
        body = f'''<div class="narrow page-hero">{crh}<h1>{esc(s['h1'])}</h1><p class="lead">{esc(s['lead'])}</p><a class="btn" href="{u(lang, '/contact/')}">{t['cta_discuss']}</a></div>
<section class="block"><div class="container narrow"><h2 class="title">{t['included']}</h2>{checks(s['includes'])}<h2 class="title" style="margin-top:2rem">{t['who_for']}</h2><p>{esc(s['who'])}</p></div></section>
<section class="block alt"><div class="container"><h2 class="title centered">{t['how_works']}</h2>{steps(t['steps'])}</div></section>
<section class="block"><div class="container narrow"><h2 class="title">{t['questions']}</h2>{fh}</div></section>
<section class="block alt"><div class="container"><h2 class="title centered">{t['related']}</h2>{rel}</div></section>
{guides_block(lang, s['slug'])}<div class="container">{band(lang)}</div>'''
        page(lang, f'/services/{s["slug"]}/', s['title'], s['desc'], body, current='services', ld=[crld, svc, fld], priority='0.8')

    # ---------------- audiences
    crh, crld = cr([(t['nav_who'], '/for/')])
    body = f'''<div class="container page-hero">{crh}<h1>{t['for_idx_h1']}</h1><p class="lead">{t['for_idx_lead']}</p></div>
<section class="block"><div class="container">{cards(lang, c['A'], '/for/')}{band(lang)}</div></section>'''
    page(lang, '/for/', t['for_idx_title'], t['for_idx_desc'], body, current='for', ld=[crld], priority='0.8')
    for a in c['A']:
        crh, crld = cr([(t['nav_who'], '/for/'), (a['short'], f'/for/{a["slug"]}/')])
        fh, fld = faq_html(a['faq'], lang)
        secs = ''.join(f'<h2 class="title" style="margin-top:1.6rem">{esc(h)}</h2>{checks(items)}' for h, items in a['sections'])
        rel = cards(lang, [SERV[r] for r in a['related']], '/services/')
        body = f'''<div class="narrow page-hero">{crh}<h1>{esc(a['h1'])}</h1><p class="lead">{esc(a['lead'])}</p><a class="btn" href="{u(lang, '/contact/')}">{t['for_cta']}</a></div>
<section class="block"><div class="container narrow">{secs}</div></section>
<section class="block alt"><div class="container"><h2 class="title centered">{t['fit']}</h2>{rel}</div></section>
<section class="block"><div class="container narrow"><h2 class="title">{t['questions']}</h2>{fh}</div></section>
<div class="container">{band(lang)}</div>'''
        page(lang, f'/for/{a["slug"]}/', a['title'], a['desc'], body, current='for', ld=[crld, fld], priority='0.8')

    # ---------------- blog
    crh, crld = cr([(t['nav_blog'], '/blog/')])
    items = ''.join(f'<a class="card" href="{u(lang, "/blog/" + p["slug"] + "/")}"><div class="tag"><bdi>{p["mins"]}</bdi> {t["min_read"]}</div><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{t["read"]} {arr(lang)}</span></a>' for p in c['P'])
    body = f'''<div class="container page-hero">{crh}<h1>{t['blog_idx_h1']}</h1><p class="lead">{t['blog_idx_lead']}</p></div>
<section class="block"><div class="container"><div class="grid">{items}</div>{band(lang)}</div></section>'''
    page(lang, '/blog/', t['blog_idx_title'], t['blog_idx_desc'], body, current='blog', ld=[crld], priority='0.8')
    for p in c['P']:
        h1 = cap(lang, p['h1'])
        crh, crld = cr([(t['nav_blog'], '/blog/'), (h1, f'/blog/{p["slug"]}/')])
        art = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['title'], 'description': p['desc'], 'datePublished': p['date'], 'dateModified': p['date'], 'inLanguage': lang,
               'author': {'@type': 'Organization', 'name': 'rytdocs', 'url': BASE + '/'}, 'publisher': {'@type': 'Organization', 'name': 'rytdocs', 'url': BASE + '/'},
               'mainEntityOfPage': BASE + u(lang, f'/blog/{p["slug"]}/'), 'image': OG, 'keywords': p['kw']}
        more = ''.join(f'<a class="card" href="{u(lang, "/blog/" + q["slug"] + "/")}"><h3>{esc(q["title"])}</h3><span class="more">{t["read"]} {arr(lang)}</span></a>' for q in [q for q in c['P'] if q['slug'] != p['slug']][:3])
        body = f'''<article><div class="narrow page-hero" style="padding-bottom:0">{crh}<h1>{esc(h1)}</h1>
<p class="meta" style="color:var(--muted)">{t['by']} <bdi>rytdocs</bdi> &middot; <bdi>{p['mins']}</bdi> {t['min_read']}</p></div>
<div class="narrow prose">{p['body']}</div></article>
<section class="block alt"><div class="container"><h2 class="title centered">{t['more_guides']}</h2><div class="grid">{more}</div></div></section>
<div class="container">{band(lang)}</div>'''
        page(lang, f'/blog/{p["slug"]}/', p['seo'], p['desc'], body, current='blog', ld=[crld, art], og_type='article', priority='0.7', lastmod=p['date'])

    # ---------------- about, contact, legal
    crh, crld = cr([(t['nav_about'], '/about/')])
    bul = ''.join(f'<li>{b}</li>' for b in t['about_bul'])
    body = f'''<div class="narrow page-hero">{crh}<h1>{t['about_h1']}</h1><p class="lead">{t['about_lead']}</p></div>
<section class="block"><div class="container narrow prose"><p>{t['about_p']}</p><h2>{t['about_how']}</h2><ul>{bul}</ul>
<h2>{t['about_tools']}</h2><p>{t['about_tools_p']}</p><h2>{t['about_where']}</h2><p>{t['about_where_p']}</p></div>
<div class="container">{band(lang, t['about_band_h'], t['about_band_p'], t['about_band_b'])}</div></section>'''
    page(lang, '/about/', t['about_title'], t['about_desc'], body, current='about', ld=[crld, {'@context': 'https://schema.org', '@type': 'AboutPage', 'name': t['about_h1'], 'url': BASE + u(lang, '/about/'), 'inLanguage': lang}], priority='0.6', full_title=True)

    crh, crld = cr([(t['nav_contact'], '/contact/')])
    body = f'''<div class="narrow page-hero">{crh}<h1>{t['contact_h1']}</h1><p class="lead">{t['contact_lead']}</p></div>
<section class="block"><div class="narrow">{contact_form(lang)}<div style="margin:2.4rem 0 0">{steps(t['contact_steps'])}</div></div></section>'''
    page(lang, '/contact/', t['contact_title'], t['contact_desc'], body, current='contact', ld=[crld, {'@context': 'https://schema.org', '@type': 'ContactPage', 'name': t['contact_h1'], 'url': BASE + u(lang, '/contact/'), 'inLanguage': lang}], priority='0.6')

    crh, crld = cr([(t['f_privacy'], '/privacy/')])
    body = f'''<div class="narrow page-hero">{crh}<h1>{t['priv_h1']}</h1><p class="lead">{t['updated']}</p></div><div class="narrow prose">{t['priv_body'].format(contact=u(lang, '/contact/'))}</div>'''
    page(lang, '/privacy/', t['priv_title'], t['priv_desc'], body, ld=[crld], priority='0.3')
    crh, crld = cr([(t['f_terms'], '/terms/')])
    body = f'''<div class="narrow page-hero">{crh}<h1>{t['terms_h1']}</h1><p class="lead">{t['updated']}</p></div><div class="narrow prose">{t['terms_body'].format(contact=u(lang, '/contact/'))}</div>'''
    page(lang, '/terms/', t['terms_title'], t['terms_desc'], body, ld=[crld], priority='0.3')


def not_found():
    e, h = T['en'], T['he']
    body = f'''<div class="container page-hero" style="text-align:center;padding-block:5rem"><h1>{e['nf_h1']}</h1>
<p class="lead" style="margin:0 auto 1.4rem">{e['nf_p']}</p><a class="btn" href="/">{e['nf_btn']}</a>
<p style="margin-top:1.6rem"><a href="/services/">{e['nav_services']}</a> &middot; <a href="/blog/">{e['nav_blog']}</a> &middot; <a href="/contact/">{e['nav_contact']}</a></p>
<hr style="margin:2.4rem auto;max-width:360px;border:0;border-top:1px solid var(--border)">
<div dir="rtl" lang="he"><h2>{h['nf_h1']}</h2><p class="lead" style="margin:.6rem auto 1.4rem">{h['nf_p']}</p><a class="btn" href="/he/">{h['nf_btn']}</a></div></div>'''
    page('en', '/404.html', 'Page not found', 'This page could not be found.', body, noindex=True, alternates=False)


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
