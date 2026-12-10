# English blog posts for rytdocs.com. Practical, no invented statistics or client stories. Voice: "we". Dates are publication dates (ISO).
POSTS = [
dict(slug='documentation-for-startups-without-a-technical-writer', date='2026-12-01', mins=5,
 title='How to Get Software Documentation for Your Startup Without a Technical Writer',
 seo='Software Documentation for Startups Without a Writer',
 h1='How to get software documentation for your startup without a technical writer',
 desc='Five steps to software documentation for startups with no technical writer: real questions, a getting-started guide, a simple home, owners and release notes.',
 kw='software documentation for startups',
 body='''
<p>Most software <a href="/for/startups/">startups</a> do not have a technical writer, and most do not need a full-time one yet. What they do need is software documentation that stops the founders and engineers from answering the same ten questions every week. Here is a plan that fits a small team, and a look at when it is worth bringing in a technical writer.</p>

<h2>1. Start from real questions, not from features</h2>
<p>Open your support inbox, your chat history and your sales-call notes. Write down every question a customer has asked in the last month, then group them. The ten biggest groups are your first ten articles. This is more useful than documenting every menu and button, because it targets the questions that cost you time.</p>

<h2>2. Write the getting-started path first</h2>
<p>A new user should reach their first success in a few minutes. Write one page that walks from sign-up (or install) to that first result, with the exact steps and one screenshot where it helps. If you only ever write one page, make it this one.</p>

<h2>3. Pick a simple home for it</h2>
<p>You do not need a heavyweight tool. Two sensible options for a small team:</p>
<ul>
<li><strong>A hosted <a href="/services/documentation-websites/">help center</a></strong> (such as Document360 or ClickHelp) if non-developers will write and update the content.</li>
<li><strong>Docs in your code repository</strong>, published with a static site generator, if your engineers will maintain it. See <a href="/blog/docs-as-code-or-help-center/">docs-as-code or a help center</a>.</li>
</ul>
<p>Either way, choose something with search and a clean URL for every page. Both help customers, and both help search engines.</p>

<h2>4. Decide who owns each page</h2>
<p>Documentation goes stale when nobody owns it. Give every article an owner (a person, not a team) and a rule: if a release changes it, the owner updates it before the release ships. That one habit matters more than any tool.</p>

<h2>5. Add release notes from day one</h2>
<p>A short, dated list of what changed gives customers confidence and gives your docs a natural update trigger. Keep each entry to a sentence or two and link to the relevant article.</p>

<h2>Where AI helps, and where it does not</h2>
<p>AI is excellent for turning rough engineering notes into a clean first draft and for checking that terminology is consistent. It cannot test your product, and it will confidently describe features that do not exist. Have someone follow every step in the product before publishing.</p>

<div class="callout"><strong>When to bring in a technical writer.</strong> If you want a solid foundation built once and then maintained lightly, a short technical writing project followed by occasional updates is usually the most economical route. See <a href="/for/startups/">documentation for startups</a>, <a href="/services/technical-writing/">technical writing services</a> and <a href="/services/ongoing-documentation-support/">extra capacity and ongoing support</a>.</div>
'''),

dict(slug='docs-as-code-or-help-center', date='2026-12-01', mins=6,
 title='Docs vs Help Center: Docs-as-Code or a Help Center Platform?',
 seo='Docs vs Help Center: Docs-as-Code or a Help Center?',
 h1='Docs-as-code or a help center platform? How to choose',
 desc='Docs-as-code or a help center for your software documentation? How to choose based on who writes it, how you release and what technical writers prefer.',
 kw='docs as code vs help center',
 body='''
<p>There are two common ways to publish software documentation. In <strong>docs-as-code</strong>, the content lives as Markdown (or similar) files in a Git repository and a static site generator builds the website. In a <strong><a href="/services/documentation-websites/">help center</a> platform</strong>, writers work in a hosted editor and the platform publishes the site. Neither is better in general. The right choice depends on your team: your technical writers, your developers and how often you ship software.</p>

<h2>Quick comparison</h2>
<table>
<thead><tr><th></th><th>Docs-as-code</th><th>Hosted help center platform</th></tr></thead>
<tbody>
<tr><td><strong>Who writes</strong></td><td>Developers and technical writers comfortable with Git</td><td>Technical writers, support staff, product managers</td></tr>
<tr><td><strong>Review process</strong></td><td>Pull requests, the same as code</td><td>Built-in drafts, approvals and roles</td></tr>
<tr><td><strong>Versioning</strong></td><td>Natural: branches and tags follow your releases</td><td>Supported, with the platform\'s own versioning tools</td></tr>
<tr><td><strong>Customisation</strong></td><td>Almost unlimited, but you maintain it</td><td>Themes and settings, within the platform\'s limits</td></tr>
<tr><td><strong>Cost</strong></td><td>Mostly time to set up and maintain</td><td>Subscription fees, less setup time</td></tr>
<tr><td><strong>Search and analytics</strong></td><td>Add and configure yourself</td><td>Usually included</td></tr>
</tbody></table>

<h2>Choose docs-as-code if&hellip;</h2>
<ul>
<li>Engineers will write or review most of the content.</li>
<li>Your documentation must be versioned alongside the product, for example one set of docs per release.</li>
<li>You want full control over design, URLs and performance.</li>
</ul>

<h2>Choose a help center platform if&hellip;</h2>
<ul>
<li>Non-developers will write and maintain the content.</li>
<li>You want roles, approvals, analytics and feedback buttons without building them.</li>
<li>You want to publish quickly and keep the maintenance burden low.</li>
</ul>

<h2>A third option: dedicated authoring tools</h2>
<p>Tools such as <a href="/services/authoring-tool-support/">MadCap Flare</a> suit teams that publish the same content to several outputs (online help, PDF, printed manuals) with a lot of reuse and conditional content. They have a steeper learning curve, and they pay off when content reuse is a real need.</p>

<h2>Whichever you choose</h2>
<ul>
<li>Plan the structure around the tasks users want to complete, not around your menus.</li>
<li>Give every page a clear title, a short description and a clean URL. <a href="/blog/make-documentation-ready-for-ai/">Both people and AI assistants rely on them.</a></li>
<li>Write down who owns what, and how a release updates the docs.</li>
</ul>
<div class="callout"><strong>Not sure which fits you?</strong> A short <a href="/services/documentation-audit-strategy/">documentation audit</a> will answer that for your team, content and budget. We also build both kinds of <a href="/services/documentation-websites/">documentation website</a>, and our technical writing covers both.</div>
'''),

dict(slug='end-user-documentation-checklist', date='2026-12-01', mins=5,
 title='End-User Documentation: A Checklist and Examples for Software',
 seo='End-User Documentation: Checklist and Examples',
 h1='End-user documentation for software: a checklist and examples',
 desc='A checklist for software end-user documentation: getting started, task guides, FAQs, troubleshooting and release notes. A starting point for technical writers.',
 kw='end user documentation for software',
 body='''
<p>End-user documentation is the content your customers read to use your software successfully. Use this checklist to see what you have, and what is missing. It is the same kind of list a technical writer works through when reviewing the documentation of a software product.</p>

<h2>Getting started</h2>
<ul>
<li>A single page that takes a new user from sign-up or install to their first success</li>
<li>System requirements and prerequisites, stated plainly</li>
<li>A short glossary of the terms your product uses</li>
</ul>

<h2>Task-based guides</h2>
<ul>
<li>One article per task, titled with a verb ("Invite a teammate", not "User management")</li>
<li>Numbered steps, one action per step, with the expected result stated</li>
<li>Screenshots only where they remove doubt, and a note of the product version they were taken from</li>
</ul>

<h2>Concepts and reference</h2>
<ul>
<li>Short explanations of how things work and why, for users who want to understand before they act</li>
<li>Reference tables for settings, limits and permissions</li>
</ul>

<h2>Answers to problems</h2>
<ul>
<li>FAQs based on questions your support team actually receives</li>
<li>Troubleshooting articles that start from the symptom the user sees ("The export is empty")</li>
<li>Known limitations, stated honestly</li>
</ul>

<h2>Change and trust</h2>
<ul>
<li>Release notes with dates, linked to the affected articles</li>
<li>A "last updated" date on every article</li>
<li>A visible way to give feedback ("Was this helpful?") and someone who reads it</li>
</ul>

<h2>Findability</h2>
<ul>
<li>Search that works, and tolerates typos and different wording</li>
<li>A clear title and short description for every page</li>
<li>Consistent terminology across all articles</li>
</ul>

<h2>End-user documentation examples</h2>
<p>What each type looks like in practice, for an imaginary invoicing app:</p>
<ul>
<li><strong>Getting-started guide:</strong> "Send your first invoice in five minutes". Three steps: add a customer, create the invoice, send it. It ends by showing the sent invoice.</li>
<li><strong>Task guide:</strong> "How to set up recurring invoices". One goal, numbered steps, one screenshot where the screen is confusing.</li>
<li><strong>Concept article:</strong> "How invoice statuses work". It explains draft, sent, paid and overdue, and what moves an invoice between them.</li>
<li><strong>Troubleshooting article:</strong> "Customer did not receive the invoice email". Likely causes, in order, with a fix for each.</li>
<li><strong>FAQ entry:</strong> "Can I change an invoice after sending it?" A direct answer in the first sentence, then the detail.</li>
<li><strong>Release note:</strong> "You can now attach PDFs to invoices". What changed, who it affects and where to find it.</li>
<li><strong>In-app help:</strong> a tooltip on the "Due date" field: "Customers see this date on the invoice and in reminders."</li>
</ul>
<p>Notice the pattern: each title describes what the reader wants to do or know, in their own words.</p>

<h2>How to use this list</h2>
<p>Go through it with a printed copy and mark each line as done, partly done or missing. The missing items that match your most common support questions are your first priorities. If you would like a second pair of eyes, that is exactly what a <a href="/services/documentation-audit-strategy/">documentation audit</a> is. And if you need the content written by technical writers, see <a href="/services/user-guides-help-content/">user guides, manuals and in-app help</a> and our <a href="/services/technical-writing/">technical writing services</a>.</p>
'''),

dict(slug='make-documentation-ready-for-ai', date='2026-12-01', mins=6,
 title='How to Make Your Software Documentation Ready for AI Assistants and Chatbots',
 seo='Make Software Docs Ready for AI Assistants',
 h1='How to make your software documentation ready for AI assistants and chatbots',
 desc='AI assistants are only as accurate as the docs behind them. How technical writers structure content, add llms.txt and prepare a knowledge base.',
 kw='AI software documentation',
 body='''
<p>More and more of your customers ask an AI assistant before they open your <a href="/services/documentation-websites/">help center</a>. If your own support chatbot is built on your software documentation, its answers can be no better than that content. The good news: the same habits that make documentation good for people also make it good for AI.</p>

<h2>1. Write small, self-contained topics</h2>
<p>AI systems usually retrieve a short passage of text, not a whole manual. A topic that depends on three earlier pages to make sense will be misunderstood out of context. Give each article one clear purpose, a specific title and enough context in its first paragraph to stand alone.</p>

<h2>2. Use consistent terminology</h2>
<p>If one page says "workspace", another says "project" and a third says "account", an assistant may treat them as three different things. Choose one term for each concept, define it in a glossary, and use it everywhere.</p>

<h2>3. Put the answer first</h2>
<p>State the key fact or action near the top of the page. Use real headings, and use lists and tables for steps and options. Clear structure helps both human readers and the systems that parse your pages.</p>

<h2>4. Keep it current, and say when it was updated</h2>
<p>An outdated article produces confident wrong answers. Put a "last updated" date on each page and remove or redirect pages for features that no longer exist.</p>

<h2>5. Make your site easy to crawl</h2>
<ul>
<li>Give every page a unique title, description and clean URL.</li>
<li>Publish a sitemap.xml and make sure your robots.txt does not block the documentation.</li>
<li>Consider an <strong>llms.txt</strong> file: a plain text or Markdown file at your site\'s root that introduces your site and links to your most useful pages for AI tools. It is a proposal, not a standard that every AI follows, but it takes minutes to add.</li>
</ul>

<h2>6. Test the assistant against the docs</h2>
<p>If you run a chatbot, ask it your top 30 support questions and compare the answers with the documentation. Every wrong answer is either a gap in the content or a page that is too vague. Fix the source, not just the prompt.</p>

<h2>7. Keep a human in the loop</h2>
<p>AI can help technical writers draft and restructure software documentation, but it cannot test your software. Someone needs to verify that every step works. That is what makes the documentation trustworthy to people and to machines.</p>

<div class="callout">We help companies prepare documentation for AI assistants and search, and we build the assistants and integrations as well. See <a href="/services/ai-ready-documentation/">AI-ready documentation</a>.</div>
'''),

dict(slug='in-house-outsourced-and-ai', date='2026-12-01', mins=5,
 title='In-House Technical Writers, Outsourcing and AI: How They Work Together on Software Documentation',
 seo='In-House Technical Writers, Outsourcing and AI',
 h1='In-house technical writers, outsourcing and AI: how they work together on software documentation',
 desc='Good software documentation is rarely either/or. See what in-house technical writers, outside support and AI tools do best, and how to combine them.',
 kw='outsourced technical writer',
 body='''
<p>"Should we hire a technical writer, outsource or use AI?" is a common question, and the honest answer is usually "a bit of each". Each one is good at different things. The best results come when they work together, with the in-house team at the center.</p>

<h2>In-house technical writers</h2>
<p><strong>Best at</strong> product knowledge, ownership and standards. They know the product, the readers and the history behind every decision, they sit close to engineering, and they decide what good looks like.</p>
<p><strong>Typical pressure points:</strong> peak release weeks, a backlog nobody has time for, an open role, and development work (tooling, <a href="/services/documentation-development/">automation</a>, site changes) that the team cannot get to.</p>

<h2>Outside technical writing support</h2>
<p><strong>Best at</strong> adding capacity and specialist skills exactly when needed: extra writers for a launch, someone to clear a backlog, an audit with fresh eyes, or developers who build the documentation tooling and sites. It scales up for a release and back down afterwards.</p>
<p><strong>What to ask for:</strong> that the outside team works in your tools and style, and leaves written hand-over notes, so nothing depends on them.</p>

<h2>AI tools</h2>
<p><strong>Best at</strong> first drafts, restructuring, consistency checks, summarising changes and turning rough notes into clear text. Fast, and inexpensive.</p>
<p><strong>Not able to</strong> use your product, notice what changed in a release, or know what your customers find confusing. Unchecked AI documentation looks polished and is sometimes wrong, which is worse than being obviously incomplete.</p>

<h2>How they fit together</h2>
<ul>
<li><strong>Your team</strong> sets the standards, owns the content and makes the final call.</li>
<li><strong>Outside support</strong> adds hands and development skills at the busiest moments.</li>
<li><strong>AI</strong> speeds up the routine work, with a person verifying the result every time.</li>
</ul>

<h2>Common mistakes</h2>
<ul>
<li>Publishing AI drafts without anyone running the product to check them.</li>
<li>Bringing in outside help without hand-over notes.</li>
<li>Splitting ownership, so nobody is sure who updates a page after a release.</li>
</ul>

<div class="callout">We work with documentation teams, not instead of them. See <a href="/for/documentation-teams/">support for documentation teams</a>, <a href="/services/ongoing-documentation-support/">extra capacity and ongoing support</a> and <a href="/services/documentation-development/">documentation development and tooling</a>.</div>
'''),

dict(slug='choosing-a-documentation-platform', date='2026-12-01', mins=6,
 title='How to Choose a Documentation Platform for Software: MadCap Flare, Document360, ClickHelp and Others',
 seo='Software Documentation Tools: How to Choose a Platform',
 h1='How to choose a software documentation platform',
 desc='How to choose a documentation platform for software. Compare MadCap Flare, Document360, ClickHelp and docs-as-code, for technical writers and developers.',
 kw='software documentation tools',
 body='''
<p>The best documentation platform for your software is the one your technical writers and developers will actually keep using. This guide helps you choose between the main types, with <a href="/services/authoring-tool-support/">MadCap Flare</a>, Document360 and ClickHelp as typical examples. Check each vendor\'s current features and pricing before deciding.</p>

<h2>Start with five questions</h2>
<ol>
<li><strong>Who will write and update the content?</strong> Writers, support staff, engineers, or all three?</li>
<li><strong>Where does it need to be published?</strong> A web <a href="/services/documentation-websites/">help center</a> only, or also PDF, printed manuals or in-product help?</li>
<li><strong>How much content is reused?</strong> Do the same paragraphs appear in many places, or for different products and editions?</li>
<li><strong>Do you need versions, languages or roles?</strong> For example one site per release, translations, or approval workflows.</li>
<li><strong>What is the budget, including time?</strong> A cheaper tool that nobody can configure is not cheap.</li>
</ol>

<h2>Three typical choices</h2>
<h3>A dedicated authoring tool, such as MadCap Flare</h3>
<p>Built for teams that publish the same source to several outputs, with heavy content reuse and conditional content. Powerful and flexible, with a learning curve and a setup cost. It rewards teams that have a dedicated writer or two.</p>
<h3>A cloud knowledge-base platform, such as Document360 or ClickHelp</h3>
<p>Browser-based authoring, hosted publishing, search, roles and analytics out of the box. Quicker to start, and easier for contributors who are not full-time writers. You work within the platform\'s design and structure.</p>
<h3>Docs-as-code</h3>
<p>Markdown files in Git, built with a static site generator. Ideal for developer-heavy teams and for versioned documentation. See <a href="/blog/docs-as-code-or-help-center/">docs-as-code or a help center</a> for a side-by-side comparison.</p>

<h2>Before you commit</h2>
<ul>
<li>Pilot your real content, not a demo, in your top two options.</li>
<li>Check how you export your content. You should always be able to leave.</li>
<li>Check how the published pages look on a phone, and how fast they load.</li>
<li>Look at the search experience. Customers judge your documentation by whether they can find the answer.</li>
</ul>

<div class="callout"><strong>Already chosen, and stuck?</strong> We help teams set up, customise and troubleshoot MadCap Flare, Document360, ClickHelp and other tools, and migrate between them. See <a href="/services/authoring-tool-support/">authoring tool support</a>.</div>
'''),

dict(slug='automation-for-documentation-teams', date='2026-12-01', mins=6,
 title='Documentation Automation for Technical Writers: Seven Checks and Workflows Worth Building',
 seo='Documentation Automation for Technical Writers',
 h1='Documentation automation for technical writers: seven checks and workflows worth building',
 desc='Seven practical automations for technical writers on software teams: link checks, style rules, publishing pipelines, release-note helpers and AI drafts.',
 kw='documentation automation for technical writers',
 body='''
<p>Technical writers and <a href="/for/documentation-teams/">documentation teams</a> on software products spend a lot of time on work that a script could do: checking links, applying the same style rule for the hundredth time, publishing a build. Automating the routine frees writers for the part only people can do. Here are seven <a href="/services/documentation-development/">automation</a>s worth considering, roughly in order of effort.</p>

<h2>1. Broken-link checking</h2>
<p>Run a link checker on every build, and fail the build (or open a ticket) when a link breaks. This is quick to set up and pays off immediately, because broken links are the most visible sign of neglected documentation.</p>

<h2>2. Style and terminology rules</h2>
<p>Prose linters can check your style guide automatically: banned words, preferred terms, heading capitalisation, sentence length. Writers still make the judgement calls, but the repetitive checks run themselves.</p>

<h2>3. A publishing pipeline</h2>
<p>When a reviewed change is merged, the <a href="/services/documentation-websites/">documentation site</a> rebuilds and publishes without manual steps. This works for docs-as-code sites, and many hosted platforms and authoring tools can be driven by scripts or build servers too.</p>

<h2>4. Release-notes helpers</h2>
<p>Pull the list of resolved issues for a release from your issue tracker into a draft, grouped by feature. A writer then edits it into clear release notes. The draft saves the collecting; the writer provides the clarity.</p>

<h2>5. Content inventory reports</h2>
<p>A script that lists every page with its owner, last-updated date and traffic or search terms shows you which content is stale and which is popular, so you can prioritise with facts.</p>

<h2>6. Screenshot and version checks</h2>
<p>Flag pages that mention an old version number, or whose screenshots are older than the last UI change. You still decide what to update, and you stop discovering outdated pages through customers.</p>

<h2>7. AI-assisted drafts and summaries</h2>
<p>AI can turn engineering notes into a first draft, summarise a long thread, or suggest a clearer title. Treat the output as a draft: a writer reviews it and someone runs the product to verify the steps. Used this way, it saves time without lowering quality.</p>

<h2>Start small</h2>
<p>Pick the one that removes the most annoying task in your week, build it, and see how the team feels. Document each automation so the team can run and change it without its builder.</p>

<div class="callout"><strong>Short on development time?</strong> This is exactly what we do for documentation teams: we build the tooling, document it, and hand it to your writers. See <a href="/services/documentation-development/">documentation development and tooling</a>.</div>
'''),
]

from content_blog_new import NEW_POSTS as _NEW
POSTS = _NEW + POSTS      # the two newest articles come first (they appear first on the home page and in the footer)
