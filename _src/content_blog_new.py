# English articles added to POSTS (see content_blog.py): written for the searches software teams actually type. Voice: "we". No invented statistics.
NEW_POSTS = [
dict(slug='documentation-for-ai-built-software', date='2026-12-12', mins=7,
 title='Built Your Product With AI? The Documentation Gap Nobody Talks About',
 seo='Documentation for AI-Built Software: The Hidden Gap',
 h1='Built your product with AI? The documentation gap nobody talks about',
 desc='AI coding tools build products fast but leave the documentation behind. What goes missing, why it matters to customers, hires and investors, and how to fix it.',
 kw='documentation for AI-built software',
 body="""
<p>AI coding tools have changed how software gets built. A founder can describe a product and have a working version in days. What these tools rarely produce is the documentation around it: how the product works, how to use it, why it was built that way and how to run it. The code ships. The knowledge stays in a chat history, or in nobody's head at all.</p>

<p>That gap is easy to ignore while the product is small. It becomes expensive the moment someone new arrives: a customer, a developer, an investor or even the next AI session.</p>

<h2>What goes missing when AI writes the code</h2>
<ul>
<li><strong>The "why".</strong> Decisions were made in prompts and discarded drafts. Nobody wrote down why the data model looks the way it does, or which shortcuts were deliberate.</li>
<li><strong>How to run it.</strong> Setup steps, environment variables, deployment and what to do when it breaks.</li>
<li><strong>How to use it.</strong> Getting-started guides, help articles and answers to the questions customers already ask.</li>
<li><strong>How to build on it.</strong> API documentation, integration guides and a clear description of what each part of the system does.</li>
<li><strong>What it does not do.</strong> Limits, known issues and unsupported cases, which AI-generated code and text tend to leave out.</li>
</ul>

<h2>Why it matters sooner than you think</h2>
<ul>
<li><strong>Customers.</strong> Without a help center, every question goes to the founders. Support becomes the job.</li>
<li><strong>New developers.</strong> Code written quickly by AI can be hard to read. Without an overview, a new hire spends weeks working out what a few pages could have explained.</li>
<li><strong>Investors and buyers.</strong> Technical due diligence asks how the system works and how risky it is. "We would have to ask the AI" is not a reassuring answer.</li>
<li><strong>Your AI tools themselves.</strong> Coding assistants work far better with good context: a clear architecture note, conventions and a list of what not to touch. Many teams now keep context files such as <code>AGENTS.md</code> for exactly this. Documentation is how you stop each new session from starting from scratch.</li>
<li><strong>Your own memory.</strong> Six months from now, you will not remember why it works the way it does.</li>
</ul>

<h2>Can't the AI just write the documentation too?</h2>
<p>It can draft it, and that is genuinely useful. But AI documentation of AI-written code has a specific risk: the model describes what the code <em>looks like</em> it does, not what the product actually does for a user. It fills gaps with plausible guesses, and it does not know which features matter to your customers. Someone has to run the product, check every step and decide what readers need. See <a href="/blog/ai-and-documentation-human-in-the-loop/">why you need a strong human in the loop</a>.</p>

<h2>The minimum documentation an AI-built product needs</h2>
<table>
<thead><tr><th>For</th><th>Document</th><th>What it answers</th></tr></thead>
<tbody>
<tr><td>Customers</td><td>Getting-started guide and top questions</td><td>How do I get my first result? What do people ask most?</td></tr>
<tr><td>Customers</td><td>Release notes</td><td>What changed, and does it affect me?</td></tr>
<tr><td>Developers</td><td>Architecture overview</td><td>What are the parts, and how do they fit together?</td></tr>
<tr><td>Developers</td><td>Setup and runbook</td><td>How do I run, deploy and fix it?</td></tr>
<tr><td>Developers and AI tools</td><td>Decisions and conventions</td><td>Why is it built this way? What must not change?</td></tr>
<tr><td>Partners</td><td>API quickstart and reference</td><td>How do I integrate with it?</td></tr>
</tbody></table>
<p>That is a small set, and it covers most of what customers, new hires and investors will ask. See <a href="/blog/types-of-software-documentation/">types of software documentation</a> for the full list, and <a href="/blog/how-to-write-api-documentation/">how to write API documentation</a> if you have an API.</p>

<h2>How to close the gap</h2>
<ol>
<li><strong>Capture the knowledge now</strong>, while the people who built it still remember. A few short interviews or a recorded walkthrough is enough to start.</li>
<li><strong>Use AI to draft</strong> from the code, the chat history and those notes.</li>
<li><strong>Verify everything against the running product.</strong> Follow each step yourself. Fix what does not match.</li>
<li><strong>Publish where people will look</strong>: a simple help center for customers, and documentation next to the code for developers.</li>
<li><strong>Make updates part of shipping.</strong> When the AI changes the code, the documentation changes in the same pull request.</li>
</ol>

<h2>Signs you have this gap</h2>
<ul>
<li>Only one person can explain how the system works.</li>
<li>Customers ask the same questions every week.</li>
<li>A new developer, contractor or AI session keeps rediscovering the same things.</li>
<li>You are preparing to raise money, sell or hire, and the technical story lives in your head.</li>
</ul>

<div class="callout"><strong>Built fast with AI, and need the documentation to catch up?</strong> We work with startups and product teams to document AI-built software: we use the product, interview the builders, draft with AI and verify every step. See <a href="/for/startups/">documentation for startups</a>, <a href="/services/technical-writing/">technical writing</a> and <a href="/services/documentation-development/">documentation development</a>, or <a href="/contact/">get in touch</a>.</div>
"""),
dict(slug='user-friendly-documentation-site', date='2026-12-11', mins=8,
 title='How to Make a Documentation Site User Friendly: Feedback, Search, Analytics and SEO',
 seo='User-Friendly Documentation Site: Search, Feedback, SEO',
 h1='How to make your documentation site user friendly: feedback, search, analytics and SEO',
 desc='Practical ways to improve a documentation site: feedback buttons, better search, analytics that show what readers need, and SEO so customers find the answers.',
 kw='user friendly documentation site',
 body="""
<p>Good content is only half of good documentation. If readers cannot find it, cannot tell whether it helped or cannot reach you when it did not, the content is wasted. A user-friendly <a href="/services/documentation-websites/">documentation website</a> is built around four things: <strong>search</strong>, <strong>feedback</strong>, <strong>analytics</strong> and <strong>SEO</strong>. Together they let readers find answers and let you see what to improve.</p>

<h2>1. Make search work properly</h2>
<p>Most readers go straight to the search box. If it returns nothing useful, they leave, or open a support ticket. Built-in search is a fine start, but a dedicated search tool usually does better.</p>
<ul>
<li><strong>Use a search service built for documentation.</strong> Options include hosted services such as Algolia DocSearch, self-hosted engines such as <a href="https://typesense.org/" rel="noopener">Typesense</a>, and static-site search such as <a href="https://pagefind.app/" rel="noopener">Pagefind</a>, which needs no server. Choose by budget, size and how much you want to run yourself.</li>
<li><strong>Tune the results.</strong> Boost titles and headings, add synonyms for the words customers really use, and set rules so the getting-started guide beats a rarely used page.</li>
<li><strong>Review what people search for.</strong> Search terms that return no results are a list of missing pages or missing keywords.</li>
<li><strong>Offer filters</strong> for product, version or audience if you have several.</li>
</ul>
<p>Many documentation platforms let you connect or customise a third-party search. See <a href="/blog/choosing-a-documentation-platform/">how to choose a documentation platform</a> and our <a href="/services/authoring-tool-support/">authoring tool support</a>.</p>

<h2>2. Collect feedback on every page</h2>
<p>Readers tell you exactly what is wrong, if you make it easy:</p>
<ul>
<li><strong>"Was this page helpful?"</strong> with yes and no buttons. It takes one click, so many people will use it.</li>
<li><strong>A short follow-up after "no"</strong>: what were you trying to do? Keep it to one optional text box.</li>
<li><strong>A way to report an error</strong>, for example a link to open an issue, or an "edit this page" link for docs-as-code sites.</li>
<li><strong>A visible route to a person</strong> when documentation is not enough: a contact form or support link on the page.</li>
</ul>
<p>Then close the loop. Review the feedback regularly, fix the pages that get the most "no" answers, and tell readers when you have acted on their comments. Feedback nobody reads teaches readers to stop sending it.</p>

<h2>3. Use analytics to see what readers need</h2>
<p>Analytics turns opinions about documentation into evidence. Useful questions to answer:</p>
<table>
<thead><tr><th>Question</th><th>What to look at</th></tr></thead>
<tbody>
<tr><td>Which pages matter most?</td><td>Most-visited pages and entry pages</td></tr>
<tr><td>What are readers looking for?</td><td>Search terms, including searches with no results</td></tr>
<tr><td>Which pages are not working?</td><td>Feedback scores, and pages readers leave quickly</td></tr>
<tr><td>Where do readers come from?</td><td>Search engines, the product, email and links</td></tr>
<tr><td>Is documentation reducing support?</td><td>Support topics compared with documented topics</td></tr>
</tbody></table>
<p>Choose a tool that suits your privacy obligations. Google Analytics is widely used; privacy-focused options include <a href="https://plausible.io/" rel="noopener">Plausible</a> and <a href="https://matomo.org/" rel="noopener">Matomo</a>. Whichever you pick, be open about it in your privacy policy, and ask for consent where the law requires it. Do not collect personal data you do not need.</p>

<h2>4. Make it easy to find through SEO</h2>
<p>Most readers meet your documentation through a search engine, not through your home page. Good documentation SEO is mostly good documentation practice:</p>
<ul>
<li><strong>One page, one topic</strong>, with a clear title that matches how people search, such as "How to reset your password", not "Account settings overview".</li>
<li><strong>Unique titles and meta descriptions</strong> on every page, within the length that search engines display.</li>
<li><strong>A proper heading structure</strong>, with one main heading and logical sub-headings.</li>
<li><strong>Short, descriptive URLs</strong> that do not change when you reorganise.</li>
<li><strong>Internal links</strong> between related pages, using descriptive link text instead of "click here".</li>
<li><strong>A sitemap</strong> submitted to Google Search Console, and a check of which pages are indexed.</li>
<li><strong>Structured data</strong> where it fits, such as FAQ markup for question-and-answer pages.</li>
<li><strong>Speed and mobile layout</strong>, because many readers arrive from a phone.</li>
<li><strong>Multilingual pages</strong> marked with language alternates, so readers get their own language.</li>
</ul>
<p>Use Search Console to see which searches bring readers to you and which pages get impressions but few clicks. Those are your best opportunities. AI assistants now read documentation too: see <a href="/blog/make-documentation-ready-for-ai/">how to make documentation ready for AI</a>.</p>

<h2>5. The basics that are easy to forget</h2>
<ul>
<li><strong>Navigation</strong> that matches how readers think, not how your team is organised.</li>
<li><strong>A getting-started path</strong> for new users on the first screen.</li>
<li><strong>Readable pages</strong>: short paragraphs, clear contrast, usable on a phone, accessible to screen readers.</li>
<li><strong>Visible dates or versions</strong>, so readers can trust that a page is current.</li>
<li><strong>Dark mode, copy buttons and anchor links</strong> where they help.</li>
</ul>

<h2>A simple order to work in</h2>
<ol>
<li>Add a helpful / not helpful button to every page.</li>
<li>Turn on analytics and read the search-term report.</li>
<li>Fix the pages with the most "no" answers and the searches with no results.</li>
<li>Improve search with a dedicated tool and tuned results.</li>
<li>Tidy titles, descriptions, headings and links for SEO, then watch Search Console.</li>
</ol>
<p>Our <a href="/services/documentation-audit-strategy/">documentation audit</a> covers all of this, and the first review is often the fastest way to see where readers are getting stuck. For setup that stays accurate over time, see <a href="/blog/automation-for-documentation-teams/">documentation automation</a>.</p>

<div class="callout"><strong>Want a documentation site that readers can actually use?</strong> We design, build and improve documentation sites, with search, feedback, analytics and SEO built in, alongside your team or on our own. See <a href="/services/documentation-websites/">documentation websites</a>, <a href="/services/documentation-audit-strategy/">documentation audit and strategy</a> or <a href="/contact/">get in touch</a>.</div>
"""),
dict(slug='resources-for-technical-writers', date='2026-12-10', mins=7,
 title='Top Resources for Technical Writers Who Want to Stay Relevant',
 seo='Top Resources for Technical Writers to Stay Relevant',
 h1='Top resources for technical writers who want to stay relevant',
 desc='The best communities, style guides, frameworks, tools and skills for technical writers to learn, from docs-as-code and APIs to working with AI.',
 kw='technical writer resources',
 body="""
<p><a href="/services/technical-writing/">Technical writing</a> is changing quickly. Documentation now lives next to code, APIs are everywhere, and AI drafts text in seconds. Writers who keep learning become more valuable, because the job moves toward structure, accuracy and judgement. This is a short, practical list of where to learn, grouped by what you want to improve.</p>

<h2>Communities and conferences</h2>
<ul>
<li><a href="https://www.writethedocs.org/" rel="noopener">Write the Docs</a>: a worldwide community for people who write documentation, with a guide for beginners, a large Slack community, local meetups and conferences. A good first stop.</li>
<li><a href="https://www.stc.org/" rel="noopener">Society for Technical Communication (STC)</a>: a long-established professional body with events, publications and certification.</li>
<li><a href="https://thegooddocsproject.dev/" rel="noopener">The Good Docs Project</a>: open-source documentation templates and a friendly place to practise on real projects.</li>
</ul>

<h2>Blogs and books</h2>
<ul>
<li><a href="https://idratherbewriting.com/" rel="noopener">I'd Rather Be Writing</a>: Tom Johnson's long-running blog covering <a href="/services/api-developer-documentation/">API documentation</a>, docs-as-code, tools and the profession.</li>
<li><strong>Docs for Developers</strong>: a book on planning, writing and publishing documentation for software, written by practising technical writers.</li>
<li><strong>Docs Like Code</strong>: a book on managing documentation with the same tools and habits as software development.</li>
</ul>

<h2>Style guides worth knowing</h2>
<ul>
<li><a href="https://developers.google.com/style" rel="noopener">Google developer documentation style guide</a>: clear, practical rules for writing about software.</li>
<li><a href="https://learn.microsoft.com/en-us/style-guide/welcome/" rel="noopener">Microsoft Writing Style Guide</a>: a reference for voice, terminology and accessibility.</li>
<li><a href="https://www.plainlanguage.gov/" rel="noopener">Plainlanguage.gov</a>: guidance on writing that readers can understand the first time.</li>
</ul>
<p>You do not have to follow any of these exactly. They are most useful for seeing how a consistent, well-reasoned style is built, so you can write your own.</p>

<h2>Frameworks for structuring content</h2>
<ul>
<li><a href="https://diataxis.fr/" rel="noopener">Diátaxis</a>: a framework that divides documentation into tutorials, how-to guides, reference and explanation. It is a clear way to decide what a page should be.</li>
<li><a href="https://developer.mozilla.org/" rel="noopener">MDN Web Docs</a>: a model of well-organised reference and guide content to study.</li>
</ul>

<h2>Skills that keep you relevant</h2>
<p>These are the areas where writers who stay in demand keep investing:</p>
<ol>
<li><strong>Docs-as-code.</strong> Learn Markdown, Git and pull requests, and how documentation is built and published automatically. See <a href="/blog/docs-as-code-or-help-center/">docs-as-code or a help center</a>.</li>
<li><strong>API documentation.</strong> Learn how REST APIs work, how to read an OpenAPI specification and how to write a quickstart. See <a href="/blog/how-to-write-api-documentation/">how to write API documentation</a>.</li>
<li><strong><a href="/services/documentation-development/">Automation</a> and linting.</strong> Tools such as <a href="https://vale.sh/" rel="noopener">Vale</a> check your style rules automatically. See <a href="/blog/automation-for-documentation-teams/">documentation automation</a>.</li>
<li><strong>Working with AI.</strong> Learn to give AI good input, check its output and set rules it follows. This is where the human in the loop matters most. See <a href="/blog/ai-and-documentation-human-in-the-loop/">AI and documentation</a> and <a href="/blog/make-documentation-ready-for-ai/">how to make documentation ready for AI</a>.</li>
<li><strong>Information architecture.</strong> Learn to structure content so people can find answers. This skill is hard to automate.</li>
<li><strong>Authoring platforms.</strong> Know at least one well, such as <a href="/services/authoring-tool-support/">MadCap Flare</a>, Document360 or ClickHelp. See <a href="/blog/choosing-a-documentation-platform/">choosing a documentation platform</a>.</li>
<li><strong>Understanding the product.</strong> Using the software, reading its code or API, and talking to developers is what makes your writing accurate.</li>
</ol>

<h2>How to keep learning without burning out</h2>
<ul>
<li>Pick <strong>one</strong> skill each quarter, not all of them.</li>
<li>Learn on a real project: contribute to an open-source documentation set or improve a page at work.</li>
<li>Keep a small portfolio of before-and-after examples.</li>
<li>Join a community and ask questions. Most writers are glad to help.</li>
<li>Read the changelog of the tools you use. It is a fast way to notice change.</li>
</ul>

<h2>The skill AI does not replace</h2>
<p>AI will keep taking over routine drafting. The writers who thrive are the ones who decide what to write, check that it is true and make sure the finished documentation meets the reader's needs. That judgement, built on understanding the product and the reader, is worth investing in.</p>

<div class="callout"><strong>Part of a documentation team that needs extra hands or tooling?</strong> We work alongside writers: extra capacity, automation, tooling and development. See <a href="/for/documentation-teams/">support for documentation teams</a> or <a href="/contact/">get in touch</a>.</div>
"""),
dict(slug='ai-and-documentation-human-in-the-loop', date='2026-12-09', mins=7,
 title='The Future of AI and Documentation: Why You Need a Human in the Loop',
 seo='AI and Documentation: The Human in the Loop',
 h1='The future of AI and documentation: why you need a strong human in the loop',
 desc='AI can draft documentation in seconds, but someone must set up the process and check the result. Why a human in the loop matters, and what that person does.',
 kw='AI documentation human in the loop',
 body="""
<p>AI has changed how documentation gets written. A first draft that once took a day now takes minutes, and that is real progress. But a draft is not a finished <a href="/services/documentation-websites/">documentation site</a>. Between the two sits a long list of decisions, checks and fixes, and AI does not make them reliably on its own. The future of documentation is not AI instead of people. It is AI working under a strong human in the loop.</p>

<h2>What AI does well</h2>
<ul>
<li><strong>Drafting</strong> a first version from notes, code or a specification.</li>
<li><strong>Rewriting</strong> for tone, length or reading level.</li>
<li><strong>Summarising</strong> long material and generating variations.</li>
<li><strong>Checking</strong> for consistency, broken patterns and style issues, when it is given clear rules.</li>
<li><strong>Translating</strong> a draft into another language, as a starting point.</li>
</ul>
<p>Used well, it removes the slow, repetitive part of the work, so people can spend their time on the parts that need judgement.</p>

<h2>Where AI goes wrong without a person</h2>
<ul>
<li><strong>It states wrong things confidently.</strong> A step that sounds right but does not match the current product still reads as fluent, correct-looking text.</li>
<li><strong>It has not used your product.</strong> It cannot tell that a button was renamed last week, or that a setting behaves differently on one plan.</li>
<li><strong>It does not know what your readers need.</strong> It can write about every feature, but not decide which five matter most to a new customer.</li>
<li><strong>It drifts.</strong> Across hundreds of pages, terms, tone and structure slowly stop matching.</li>
<li><strong>It cannot be held accountable.</strong> When documentation is wrong, someone has to own the fix.</li>
</ul>
<p>None of this means "do not use AI". It means somebody has to stay responsible for the result.</p>

<h2>What a human in the loop actually does</h2>
<p>The phrase can sound like someone who glances at AI output at the end. A strong human in the loop does much more, and does most of it <em>before</em> any text is generated.</p>
<ol>
<li><strong>Sets up the process.</strong> Decides what is documented, for whom, in which structure, with which templates, terminology and style rules.</li>
<li><strong>Chooses the tools.</strong> Picks the authoring platform, the way AI is used and the places where it should not be.</li>
<li><strong>Feeds AI the right material.</strong> Good input (accurate notes, the real product, approved terminology) is what separates useful drafts from plausible nonsense.</li>
<li><strong>Verifies every claim.</strong> Uses the product, runs the steps and the code samples, and checks them with the people who built it.</li>
<li><strong>Manages the workflow.</strong> Reviews, approvals, updates when the product changes and retirement of outdated pages.</li>
<li><strong>Checks the finished site against real needs.</strong> Can a new customer find the answer? Does it work on a phone? Is it correct in every language? Can search engines and AI assistants read it?</li>
</ol>

<h2>The finished site is the real test</h2>
<p>It is easy to measure how fast content was produced. It is harder, and more important, to ask whether the finished documentation does its job. A person responsible for the whole result checks things that no single draft shows:</p>
<ul>
<li><strong>Coverage:</strong> are the most common tasks and questions all answered?</li>
<li><strong>Accuracy:</strong> does every step match the product as it is today?</li>
<li><strong>Navigation and search:</strong> can people find what they need without knowing your terms?</li>
<li><strong>Consistency:</strong> the same words, the same structure, the same tone, throughout.</li>
<li><strong>Accessibility and speed:</strong> readable by everyone, quick on a phone.</li>
<li><strong>Discoverability:</strong> structured so that search engines and AI assistants can quote it correctly. See <a href="/blog/make-documentation-ready-for-ai/">how to make documentation ready for AI</a>.</li>
</ul>

<h2>Why this matters more as AI improves</h2>
<p>As AI drafts get better, they get harder to check, because errors become subtler and the writing more convincing. At the same time, more of your readers arrive through an AI assistant that summarises your documentation. If the source is wrong or unclear, the wrong answer spreads further and faster. Reliable, well-structured documentation becomes more valuable, and the person who guarantees it becomes more important, not less.</p>

<h2>What to look for in that person or team</h2>
<ul>
<li>Experience writing and structuring documentation, not only prompting an AI tool.</li>
<li>Enough technical skill to run the product, read the code or API and test the steps.</li>
<li>Comfort with the tooling: authoring platforms, docs-as-code, <a href="/services/documentation-development/">automation</a> and AI workflows. See <a href="/blog/automation-for-documentation-teams/">documentation automation</a>.</li>
<li>A habit of checking the final result from the reader's side.</li>
<li>Willingness to work with your developers, support and product people.</li>
</ul>
<p>It can be a hire, a member of your <a href="/for/documentation-teams/">documentation team</a> who grows into the role, or an outside specialist. See <a href="/blog/in-house-outsourced-and-ai/">how in-house writers, outside support and AI work together</a>.</p>

<h2>A simple way to start</h2>
<ol>
<li>Pick one product area and write down who reads it and what they need to do.</li>
<li>Agree the style, terminology and structure the content must follow.</li>
<li>Let AI draft within those rules, and have one person own the review.</li>
<li>Test every step against the real product before publishing.</li>
<li>Review the finished pages as a new reader would, then repeat for the next area.</li>
</ol>

<div class="callout"><strong>Need someone to own the process?</strong> We use AI to move fast and stay accountable for the result: we set up the workflow, verify the content and check that the finished site meets your needs. We work alongside documentation teams or on our own. See <a href="/services/ai-ready-documentation/">AI-ready documentation</a>, <a href="/services/documentation-development/">documentation development and tooling</a> or <a href="/contact/">get in touch</a>.</div>
"""),
dict(slug='how-to-write-api-documentation', date='2026-12-08', mins=8,
 title='How to Write API Documentation Developers Actually Use',
 seo='How to Write API Documentation: A Practical Guide',
 h1='How to write API documentation that developers actually use',
 desc='How to write API documentation: what to include, how to write a quickstart, document errors and keep it accurate as your API changes.',
 kw='how to write API documentation',
 body="""
<p>Good <a href="/services/api-developer-documentation/">API documentation</a> gets a developer from "what is this?" to a working request in minutes. Poor documentation sends them to your support team, or to a competitor. This guide covers what to include, how to structure it and how to keep it accurate.</p>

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
<p>For a software company, <a href="/services/technical-writing/">technical writing</a> usually covers some or all of these:</p>
<ul>
<li><strong><a href="/services/user-guides-help-content/">User guides</a> and how-to articles</strong>, so customers can complete real tasks.</li>
<li><strong>Getting-started guides and tutorials</strong>, so new users reach their first success quickly.</li>
<li><strong><a href="/services/api-developer-documentation/">API documentation</a></strong>: reference, quickstarts and code samples for developers.</li>
<li><strong>Release notes</strong>, so users know what changed.</li>
<li><strong><a href="/services/documentation-websites/">Help center</a> and knowledge base articles</strong>, including FAQs and troubleshooting.</li>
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
 title='Types of Software and Technical Documentation: A Complete List',
 seo='Types of Software & Technical Documentation',
 h1='Types of software and technical documentation: a complete list',
 desc='Every type of software documentation in one list: user guides, API docs, release notes, admin guides, internal docs and more, with who writes each and when.',
 kw='types of software documentation',
 body="""
<p>"Documentation" covers many different documents, written for different readers. This list helps you see which types of software documentation exist, who each one is for, and which you need first.</p>

<h2>For users</h2>
<ul>
<li><strong>Getting-started guide:</strong> the path from sign-up or install to a first success.</li>
<li><strong><a href="/services/user-guides-help-content/">User guide</a> or manual:</strong> task-by-task instructions for the product.</li>
<li><strong>Tutorials and how-to articles:</strong> short, goal-focused lessons.</li>
<li><strong>FAQs and troubleshooting:</strong> answers to common questions and problems.</li>
<li><strong>In-app help:</strong> tooltips, empty states and onboarding messages.</li>
<li><strong>Release notes:</strong> what changed in each version.</li>
<li><strong><a href="/services/documentation-websites/">Help center</a> or knowledge base:</strong> the searchable home for all of the above.</li>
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

<h2>Technical documentation types, grouped by category</h2>
<p>"Technical documentation" is the wider term. It covers software documentation and the documents around it. Most of it falls into four categories:</p>
<table>
<thead><tr><th>Category</th><th>Examples</th></tr></thead>
<tbody>
<tr><td>Product or user documentation</td><td>User guides, help center articles, tutorials, release notes, in-app help</td></tr>
<tr><td>Developer documentation</td><td>API reference, quickstarts, SDK guides, code samples, integration guides</td></tr>
<tr><td>System and IT documentation</td><td>Installation and admin guides, architecture overviews, runbooks, network and system documentation</td></tr>
<tr><td>Process and project documentation</td><td>Requirements, specifications, design documents, test plans, internal process guides</td></tr>
</tbody></table>
<p>Customers mostly see the first two. The last two keep your own team working, and are often where documentation is weakest.</p>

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
<p>For most software <a href="/for/startups/">startups</a>: a <strong>getting-started guide</strong>, answers to your <strong>ten most common support questions</strong>, <strong>release notes</strong> and, if you have an API, a <strong>quickstart</strong>. Everything else can follow. See <a href="/blog/documentation-for-startups-without-a-technical-writer/">software documentation for startups</a>.</p>

<div class="callout">We write every type on this list, for software companies and alongside documentation teams. See <a href="/services/technical-writing/">technical writing services</a>, <a href="/services/api-developer-documentation/">API and developer documentation</a> and <a href="/services/user-guides-help-content/">user guides and in-app help</a>.</div>
"""),
]
