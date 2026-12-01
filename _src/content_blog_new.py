# English articles added to POSTS (see content_blog.py): written for the searches software teams actually type. Voice: "we". No invented statistics.
NEW_POSTS = [
dict(slug='what-does-a-technical-writer-do', date='2026-12-01', mins=6,
 title='What Does a Technical Writer Do? A Guide for Software Companies',
 seo='What Does a Technical Writer Do? A Software Guide',
 h1='What does a technical writer do for a software company?',
 desc='What technical writers do for software companies: user guides, API docs, release notes and more, how they work with developers, and when your team needs one.',
 kw='what does a technical writer do',
 body="""
<p>A technical writer turns how a software product works into clear instructions that other people can follow. If your customers, developers or colleagues ever need to understand your software without asking you, a technical writer is the person who makes that possible.</p>

<h2>What technical writers produce</h2>
<p>For a software company, technical writing usually covers some or all of these:</p>
<ul>
<li><strong>User guides and how-to articles</strong>, so customers can complete real tasks.</li>
<li><strong>Getting-started guides and tutorials</strong>, so new users reach their first success quickly.</li>
<li><strong>API documentation</strong>: reference, quickstarts and code samples for developers.</li>
<li><strong>Release notes</strong>, so users know what changed.</li>
<li><strong>Help center and knowledge base articles</strong>, including FAQs and troubleshooting.</li>
<li><strong>In-app text</strong>: tooltips, empty states and onboarding messages.</li>
<li><strong>Internal documentation</strong>: process guides, onboarding material and a style guide.</li>
</ul>
<p>For the full list, see <a href="/blog/types-of-software-documentation/">types of software documentation</a>.</p>

<h2>How a technical writer works</h2>
<ol>
<li><strong>Learns the product</strong> by using it, not only by reading about it.</li>
<li><strong>Talks to the people who know it</strong>: developers, product managers and support staff.</li>
<li><strong>Tests every step</strong>, so the instructions are checked, not guessed.</li>
<li><strong>Writes and structures</strong> the content around the reader's task.</li>
<li><strong>Reviews with experts</strong>, then publishes it where customers will find it.</li>
<li><strong>Keeps it current</strong> as the software changes.</li>
</ol>

<h2>Skills that matter</h2>
<ul>
<li>Writing clearly for a specific reader, and cutting what that reader does not need.</li>
<li>Curiosity about how the software works, and patience to test it properly.</li>
<li>Structuring information so that people can find the answer quickly.</li>
<li>Working with developers and tools: authoring platforms such as MadCap Flare, Document360 and ClickHelp, or docs-as-code with Markdown and Git.</li>
</ul>

<h2>When does a software company need a technical writer?</h2>
<ul>
<li>Your support team answers the same questions every week.</li>
<li>Developers spend time writing documentation instead of building.</li>
<li>Releases ship without updating the documentation.</li>
<li>New customers or new hires take too long to get started.</li>
<li>Developers outside your company struggle to adopt your API.</li>
</ul>
<p>You do not always need a full-time hire. Many software companies start with a short technical writing project that builds the foundation, then add <a href="/services/ongoing-documentation-support/">ongoing support</a> as the product grows. See <a href="/blog/in-house-outsourced-and-ai/">how in-house technical writers, outside support and AI work together</a>.</p>

<h2>What technical writers do not do</h2>
<p>They do not replace engineers, and they are not a substitute for a clear product. AI has changed the tools, and it speeds up drafting and checking, but someone still has to use the software, verify each step and decide what readers need. That judgement is the core of the job.</p>

<div class="callout"><strong>Need a technical writer, or help for the one you have?</strong> We write alongside documentation teams or on our own. See <a href="/services/technical-writing/">technical writing services</a> and <a href="/for/documentation-teams/">support for documentation teams</a>.</div>
"""),

dict(slug='types-of-software-documentation', date='2026-12-01', mins=6,
 title='Types of Software Documentation: A Complete List for Product Teams',
 seo='Types of Software Documentation: A Complete List',
 h1='Types of software documentation: a complete list',
 desc='Every type of software documentation in one list: user guides, API docs, release notes, admin guides, internal docs and more, with who writes each and when.',
 kw='types of software documentation',
 body="""
<p>"Documentation" covers many different documents, written for different readers. This list helps you see which types of software documentation exist, who each one is for, and which you need first.</p>

<h2>For users</h2>
<ul>
<li><strong>Getting-started guide:</strong> the path from sign-up or install to a first success.</li>
<li><strong>User guide or manual:</strong> task-by-task instructions for the product.</li>
<li><strong>Tutorials and how-to articles:</strong> short, goal-focused lessons.</li>
<li><strong>FAQs and troubleshooting:</strong> answers to common questions and problems.</li>
<li><strong>In-app help:</strong> tooltips, empty states and onboarding messages.</li>
<li><strong>Release notes:</strong> what changed in each version.</li>
<li><strong>Help center or knowledge base:</strong> the searchable home for all of the above.</li>
</ul>

<h2>For administrators and IT</h2>
<ul>
<li><strong>Installation and upgrade guides</strong></li>
<li><strong>Administration and configuration guides</strong></li>
<li><strong>System requirements and compatibility information</strong></li>
<li><strong>Security and compliance documentation</strong></li>
</ul>

<h2>For developers</h2>
<ul>
<li><strong>API reference:</strong> endpoints, parameters, responses and errors, often generated from an OpenAPI description.</li>
<li><strong>Quickstart:</strong> a first working request in minutes.</li>
<li><strong>SDK and integration guides</strong></li>
<li><strong>Webhooks, authentication and limits</strong></li>
<li><strong>Changelog and migration guides</strong></li>
</ul>

<h2>Internal documentation</h2>
<ul>
<li><strong>Architecture and design documents</strong></li>
<li><strong>Runbooks and process guides</strong></li>
<li><strong>Onboarding material for new team members</strong></li>
<li><strong>A style guide and terminology list</strong>, so everyone writes consistently</li>
</ul>

<h2>Who usually writes what</h2>
<table>
<thead><tr><th>Type</th><th>Main reader</th><th>Usually written by</th></tr></thead>
<tbody>
<tr><td>User guide, tutorials, help center</td><td>Customers</td><td>Technical writers, with support and product input</td></tr>
<tr><td>Release notes</td><td>Customers</td><td>Technical writers or product managers</td></tr>
<tr><td>API reference and quickstart</td><td>Developers</td><td>Technical writers with engineers</td></tr>
<tr><td>Admin and installation guides</td><td>IT staff</td><td>Technical writers</td></tr>
<tr><td>Architecture and runbooks</td><td>Your own team</td><td>Engineers, often edited by a technical writer</td></tr>
</tbody></table>

<h2>Which do you need first?</h2>
<p>For most software startups: a <strong>getting-started guide</strong>, answers to your <strong>ten most common support questions</strong>, <strong>release notes</strong> and, if you have an API, a <strong>quickstart</strong>. Everything else can follow. See <a href="/blog/documentation-for-startups-without-a-technical-writer/">software documentation for startups</a>.</p>

<div class="callout">We write every type on this list, for software companies and alongside documentation teams. See <a href="/services/technical-writing/">technical writing services</a>, <a href="/services/api-developer-documentation/">API and developer documentation</a> and <a href="/services/user-guides-help-content/">user guides and in-app help</a>.</div>
"""),
]
