# English articles added to POSTS (see content_blog.py): written for the searches software teams actually type. Voice: "we". No invented statistics.
NEW_POSTS = [
dict(slug='how-to-write-api-documentation', date='2026-12-08', mins=8,
 title='How to Write API Documentation Developers Actually Use',
 seo='How to Write API Documentation: A Practical Guide',
 h1='How to write API documentation that developers actually use',
 desc='How to write API documentation: what to include, how to write a quickstart, document errors and keep it accurate as your API changes.',
 kw='how to write API documentation',
 body="""
<p>Good API documentation gets a developer from "what is this?" to a working request in minutes. Poor documentation sends them to your support team, or to a competitor. This guide covers what to include, how to structure it and how to keep it accurate.</p>

<h2>What good API documentation contains</h2>
<p>Developers use API documentation in three different ways, and each needs its own content:</p>
<table>
<thead><tr><th>Developer is asking</th><th>Content that answers it</th></tr></thead>
<tbody>
<tr><td>"What does this do, and is it for me?"</td><td>Overview and use cases</td></tr>
<tr><td>"How do I make my first call?"</td><td>Authentication and a quickstart</td></tr>
<tr><td>"How do I do this specific task?"</td><td>Task-based guides</td></tr>
<tr><td>"What exactly does this endpoint accept and return?"</td><td>Reference</td></tr>
<tr><td>"Why did this fail?"</td><td>Errors, status codes and troubleshooting</td></tr>
<tr><td>"What changed?"</td><td>Changelog and versioning notes</td></tr>
</tbody></table>
<p>Many teams only publish the reference, which is generated from the spec. That is necessary, but it is not enough. A reference answers "what", not "how" or "why".</p>

<h2>Step 1: Write an overview that says who the API is for</h2>
<p>Start with two or three sentences: what the API does, what a developer can build with it and what they need before they begin. Add a short list of common use cases. A reader should know within thirty seconds whether this is the right API.</p>

<h2>Step 2: Explain authentication first</h2>
<p>Authentication is where most developers get stuck first. Explain how to get credentials, where to send them and what a failed authentication looks like. Show the exact header, using a placeholder such as <code>YOUR_API_KEY</code> in place of a real key. Never put a real key, token or secret in documentation.</p>

<h2>Step 3: Write a quickstart that works in five minutes</h2>
<p>The quickstart is the most important page you will write. A good one:</p>
<ol>
<li>Lists the prerequisites in one place.</li>
<li>Walks through <strong>one</strong> complete task, from credentials to a visible result.</li>
<li>Gives a request that can be copied and run as it is.</li>
<li>Shows the expected response, so the developer knows it worked.</li>
<li>Ends with clear next steps.</li>
</ol>
<p>Then test it yourself, on a clean machine, following only the page. Every place you have to guess is a place a reader will give up.</p>

<h2>Step 4: Document every endpoint in the same way</h2>
<p>Consistency lets developers find things without thinking. For each endpoint include:</p>
<ul>
<li><strong>Purpose</strong>: one sentence on what it does.</li>
<li><strong>Method and path</strong>, for example <code>GET /v1/orders/{id}</code>.</li>
<li><strong>Parameters</strong>: name, type, whether it is required, what it means and its allowed values.</li>
<li><strong>Request example</strong> and <strong>response example</strong>, using realistic data.</li>
<li><strong>Errors</strong> this endpoint can return, and what causes each.</li>
<li><strong>Notes</strong> on limits, side effects, permissions and pagination.</li>
</ul>
<p>If you have an OpenAPI specification, generate the reference from it, so it never drifts from the real API. The specification does not explain <em>when</em> or <em>why</em> to use an endpoint, so add that by hand.</p>

<h2>Step 5: Show code in the languages your developers use</h2>
<p>Examples are what most developers read first. Provide them in the languages your customers actually use, keep them short and make sure each one runs. A <code>curl</code> example is a good baseline because it works everywhere. Use realistic values, not <code>foo</code> and <code>bar</code>.</p>

<h2>Step 6: Document errors properly</h2>
<p>Developers spend more time handling failures than successes. For every error, state the status code, the error message or code your API returns, what usually causes it and how to fix it. A clear errors page does more to reduce support requests than almost any other page. If you send webhooks, document the payloads, the retry behaviour and how to verify that a message is genuine.</p>

<h2>Step 7: Cover the things that surprise people</h2>
<ul>
<li><strong>Rate limits</strong> and what happens when they are exceeded.</li>
<li><strong>Pagination</strong> and how to get every result.</li>
<li><strong>Versioning</strong> and how long old versions are supported.</li>
<li><strong>Idempotency</strong> and what is safe to retry.</li>
<li><strong>Environments</strong>: how a sandbox differs from production.</li>
</ul>

<h2>Step 8: Keep it accurate as the API changes</h2>
<p>Documentation that is wrong is worse than documentation that is missing. Build upkeep into the release process:</p>
<ul>
<li>Generate the reference from the specification, and check for changes automatically.</li>
<li>Make "documentation updated" part of the definition of done for any API change.</li>
<li>Publish a changelog, and mark deprecated endpoints clearly with their end date.</li>
<li>Run your code examples as tests where you can.</li>
</ul>
<p>For teams who keep documentation next to the code, see <a href="/blog/docs-as-code-or-help-center/">docs-as-code or a help center</a> and <a href="/blog/automation-for-documentation-teams/">documentation automation</a>.</p>

<h2>A checklist before you publish</h2>
<ul>
<li>Can a new developer make a successful first call from the quickstart alone?</li>
<li>Does every endpoint have a request example, a response example and a list of errors?</li>
<li>Is authentication explained with a copyable example?</li>
<li>Are rate limits, pagination and versioning covered?</li>
<li>Does the reference come from the specification?</li>
<li>Has someone who did not build the API followed it from start to finish?</li>
</ul>

<h2>Writing for AI tools as well as people</h2>
<p>More developers now ask an AI assistant how to use an API before they open the documentation. Clear headings, complete examples and consistent terms help assistants quote you correctly. See <a href="/blog/make-documentation-ready-for-ai/">how to make documentation ready for AI</a>.</p>

<div class="callout"><strong>Want help with your API documentation?</strong> We write quickstarts, references and guides, and set up the tooling that keeps them accurate. See <a href="/services/api-developer-documentation/">API and developer documentation services</a>, or <a href="/contact/">get in touch</a>.</div>
"""),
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
