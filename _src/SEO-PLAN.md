# rytdocs.com: positioning, SEO plan and launch checklist

(This file lives in `_src/`, which GitHub Pages does not publish. Note that the repository itself is public, so nothing private belongs here.
Rebuild the site with `python _src/build.py`, check it with `python _src/check.py`.)

## 1. Positioning

| Before | Now |
|---|---|
| One page, "Documentation Done Right", for "Israeli high-tech companies" | "AI-native documentation & development": end-to-end documentation for software companies, startups and documentation teams, plus tooling, websites and apps |
| Three generic service cards | 10 service pages, 4 audience pages, 7 guides, each aimed at a search someone actually types |
| English only | English (`/`) and Hebrew (`/he/`), with a language toggle and hreflang pairs |

**Core message:** AI-native speed, human-verified accuracy, structured content that works for people, search engines and AI assistants, and development skills on top of the writing.

**Tone rule: we work alongside documentation teams, never instead of them.** The home page says "with your team or on its own", there is a dedicated page for documentation teams (extra capacity, development, automation), and the "no writer" pages are framed as covering a gap (open role, leave, stretched team), not replacing anyone.

**Voice:** "we" (a documentation and development practice). The business is named as run by Yaacov Teller (יעקב טלר) on the About page, in the structured data and in llms.txt. No other personal name appears on the site or in this repository's files.

## 2. Pages

- **Services (10):** technical writing; documentation websites; **documentation development & tooling (new, for documentation teams)**; API and developer docs; user guides; documentation audit; AI-ready documentation; extra capacity and ongoing support; authoring tool support (MadCap Flare, Document360, ClickHelp); websites and apps.
- **Audiences (4):** **documentation teams (new)**; startups; teams short on writers; Israeli tech companies.
- **Guides (7):** startups without a writer; docs-as-code vs help center; end-user documentation checklist; AI-ready docs; in-house, outsourced and AI working together; choosing a platform; **documentation automation (new)**.
- **Other:** About, Contact, Privacy, Terms, a bilingual 404, sitemap.xml (with language alternates), robots.txt, llms.txt.
- Every page exists in Hebrew at `/he/...` with the same address after the language folder.

## 3. Keyword map

| Page | Primary keyword (English) | Hebrew keyword |
|---|---|---|
| Home | AI documentation services, documentation and development | תיעוד ופיתוח מבוססי AI |
| technical-writing | technical writing services | שירותי כתיבה טכנית |
| documentation-websites | documentation website | אתר תיעוד |
| documentation-development | documentation development | פיתוח תיעוד |
| api-developer-documentation | API documentation services | שירותי תיעוד API |
| user-guides-help-content | end user documentation | תיעוד למשתמשי קצה |
| documentation-audit-strategy | documentation audit | ביקורת תיעוד |
| ai-ready-documentation | AI documentation | תיעוד ל-AI |
| ongoing-documentation-support | outsourced documentation support | תמיכה בתיעוד |
| authoring-tool-support | MadCap Flare consultant | יועץ MadCap Flare |
| web-and-app-development | custom app development | פיתוח אפליקציות |
| for/documentation-teams | documentation team support | תמיכה בצוותי תיעוד |
| for/startups | documentation for startups | תיעוד לסטארטאפים |
| for/teams-short-on-writers | outsourced technical writer | כותב טכני חיצוני |
| for/israeli-tech-companies | technical writer Israel | כותב טכני בישראל |

## 4. Backlog of further articles (one every week or two; quality beats volume)

*For documentation teams (the new focus)*: style linting with Vale; docs-as-code workflow for writers new to Git; content reuse and single-sourcing explained; measuring documentation with a few useful metrics; how to propose a documentation tooling budget; running a documentation review without slowing releases.
*Beginner and checklist*: how to write a user guide; how to write release notes people read; documentation style guide template; getting-started guide template; FAQ page best practices.
*API*: how to write API documentation developers love; OpenAPI documentation: what the spec does not cover; what a good API quickstart contains; documenting webhooks and error codes.
*Platforms*: MadCap Flare alternatives; Document360 vs ClickHelp: how to compare; migrating documentation from Word or PDF to a help center; Docusaurus vs MkDocs.
*AI*: does AI replace technical writers? (an honest answer: no, and how teams use it); documentation for an AI chatbot (RAG); what is llms.txt; AI-assisted technical writing that stays accurate; how AI search cites your documentation.
*Business*: how much does technical writing cost (pricing models, no invented numbers); when to add outside capacity; what a documentation audit covers.
*Development*: progressive web app or native Android app; how to publish an Android app to Google Play; website vs web app.
*Hebrew*: each of the above can get a Hebrew twin. Hebrew-first articles on "כותב טכני" and "תיעוד טכני" are worth considering because there is less competition in Hebrew search.

## 5. The 20-point launch checklist, scored

| # | Item | Status | Notes |
|---|---|---|---|
| 1 | Privacy policy page | Done | /privacy/ (and /he/privacy/); the existing app policy was updated for test versions |
| 2 | Terms page | Done | Short; have it read once by someone qualified |
| 3 | API keys off the front end | Pass | No keys; the Formspree form ID is meant to be public |
| 4 | Force HTTPS | **Needs your OK** | GitHub Pages "Enforce HTTPS" is currently OFF |
| 5 | Cookie banner | Not needed | No cookies or trackers; theme choice is in local storage. Revisit if analytics are added |
| 6 | Meta title + description on every page | Done | Unique, in length limits, in both languages (checked by `_src/check.py`) |
| 7 | Social preview image | Done | 1200x630, new positioning, used on every page |
| 8 | Favicon | Pass | Existing favicon.ico kept |
| 9 | Sitemap and robots.txt | Done | 58 URLs with language alternates; llms.txt in both languages |
| 10 | Alt text on images | Pass | No content images; the social image has alt text in its tags |
| 11 | Compress images | Pass | One image, 127 KB; no web fonts |
| 12 | Load speed | Pass (local) | One small CSS file, one small script, no external requests. Run PageSpeed Insights after publishing |
| 13 | Colour contrast | Fixed | Buttons and gradient text darkened to pass |
| 14 | Mobile | Fixed | The old mobile page had no navigation; there is now a menu. No sideways scrolling, in either direction of text |
| 15 | Custom 404 | Done | Bilingual |
| 16 | Broken links | Pass | `_src/check.py` checks every internal link and anchor in both languages |
| 17 | Form validation | Done | Required fields, email check, messages in the page's language |
| 18 | Spam protection | Done | Hidden honeypot field; add reCAPTCHA or Formspree's spam filter if spam appears |
| 19 | Analytics | **Needs a decision** | None yet. Options: GoatCounter (free, no cookies), or the Google Sheet approach used for the test site |
| 20 | One clear call to action per page | Done | Every page leads to the contact form |

## 6. Things to do after publishing (minutes each)

1. **Enforce HTTPS** in the repository settings (Pages).
2. **Google Search Console:** add rytdocs.com, verify, submit `https://rytdocs.com/sitemap.xml`. Do the same in Bing Webmaster Tools (import from Search Console).
3. **Link to the site** from the business's LinkedIn and any directories for technical writers and developers.
4. **Have a native Hebrew speaker read the Hebrew pages** once. They were written directly in Hebrew, but terminology for this field varies.
5. **Share each new article** in a short post.

## 7. Facts assumed (please confirm; edit in `_src/i18n.py`, `content_pages.py`, `content_pages_he.py`)

- The practice is based in Israel and writes documentation in English (it does not offer Hebrew documentation; the website itself is available in Hebrew).
- It works with MadCap Flare, Document360, ClickHelp and docs-as-code (Markdown, Git, static site generators, Docusaurus, MkDocs).
- It builds documentation tooling and automation, websites, web apps and Android apps.
- It works remotely with companies anywhere.
- No client names, years of experience, statistics or testimonials are claimed. Add real ones when available; they raise conversion more than anything else here.

## 8. Privacy of the owner's name

The site and these source files name only Yaacov Teller. Two things outside the files can still show another name, and need a decision:
- **The GitHub repository address and commit history** are public and show the GitHub account name. New commits for this site use a neutral author name, but the repository's address and its older commits (and the first version of the old page) still carry the previous name. Cleaning that means publishing from a new repository under a neutral account or organisation with a fresh history.
- **Domain registration (WHOIS)** is separate from the site; check that privacy protection is on.
