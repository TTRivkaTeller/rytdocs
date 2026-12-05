# -*- coding: utf-8 -*-
# Interface and page strings for rytdocs.com, English and Hebrew. The Hebrew was written directly (not machine-translated); please have a native speaker read it.
# Voice: "we" (אנחנו). The person behind the business is named only on the About page: Yaacov Teller / יעקב טלר.

T = {
'en': dict(
  lang='en', dir='ltr', locale='en_US', pfx='', other='he', toggle_label='עברית', toggle_title='עברית',
  skip='Skip to content', menu='Menu', dark='Dark mode', home='Home', logo_aria='rytdocs home',
  nav_services='Services', nav_who="Who it's for", nav_blog='Blog', nav_about='About', nav_contact='Contact',
  cookie_text='We use analytics cookies only with your consent.', cookie_more='Privacy policy', cookie_accept='Accept', cookie_reject='Decline', f_services='Services', f_who="Who it's for", f_company='Company', f_latest='Latest articles', f_about='About', f_contact='Contact', f_blog='Blog', f_privacy='Privacy', f_terms='Terms',
  min_read='min read', by='By', learn_more='Learn more', read='Read', guide='Guide', all_articles='All articles',
  included='What is included', who_for='Who it is for', questions='Questions', related='Related services', more_guides='More guides', fit='Services that fit', how_works='How it works',
  steps=[('Talk', 'A short call or message about your product and goals.'), ('Scope', 'A clear plan, timeline and price before we start.'), ('Deliver', 'Work in stages, reviewed with you as it goes.'), ('Hand over', 'Everything documented, so your team can carry on.')],
  cta_discuss='Discuss your project', cta_plan='Get a documentation plan', cta_band_h='Tell us about your project', cta_band_p='A short message is enough. We will reply with questions or a suggested next step.', cta_band_b='Start a conversation',
  form_name='Name', form_email='Email', form_company='Company', form_optional='(optional)', form_message='What do you need?', form_ph='A few lines about your product, your users and what is missing today.', form_send='Send message',
  form_note='We use your details only to reply to you. See the <a href="{privacy}">privacy policy</a>.', form_sending='Sending…', form_ok='Thank you! Your message is on its way, and we will be in touch soon.', form_err='Sorry, that did not send. Please try again in a moment.',
  home_title='rytdocs | Technical Writing & Documentation in Israel',
  home_desc='Technical writing and documentation in Israel: user guides, help centers, API docs and tooling for software companies and teams. AI-native, human-checked.',
  eyebrow='AI-native documentation &amp; development',
  h1='End-to-end documentation for your product, <strong>with your team or on its own</strong>.',
  lead='We write, structure and publish the documentation your customers rely on: user guides, help centers and API docs. We work alongside your documentation team, or cover the gap if you have none. AI-native workflows make it fast, and human experts make it right. We also develop the tools, websites and apps around it.',
  who_t='Who we work with', who_s='Documentation teams, startups and software companies that need documentation their customers actually use.',
  proc_t='From first question to published docs', proc_s='One partner from the first conversation to the live site.',
  proc=[('Understand', 'A short conversation about your product, your users and what is missing today.'), ('Plan', 'A clear scope: what to write, where it lives, and in what order.'), ('Create', 'Written with AI-assisted speed, tested in the product, reviewed with your team.'), ('Publish &amp; maintain', 'Live on a fast, searchable site, with an update routine that outlasts us.')],
  svc_t='What we do', svc_s='Documentation, the platforms it lives on, the tooling around it, and the websites and apps beyond.',
  ai_t='AI-native, human-checked', ai_p='AI changed how documentation gets written, and it should lower your costs. It does not know whether a step works in your product. So we use AI for what it does well, and our people take responsibility for what it cannot do:',
  ai_b=['AI drafts, restructures and checks consistency, so you pay for expertise rather than typing', 'We run the product and test every step, so what is published is true', 'Your content is structured for people, search engines and AI assistants alike', 'You get clear hand-over notes, so you are never dependent on us'], ai_link='See AI-ready documentation &rarr;',
  teams_t='Working with documentation teams', teams_p='Already have writers? We work with your documentation team, not instead of it: extra capacity for busy releases, plus the development and automation work that documentation teams rarely have time for. Your writers keep ownership of the content.', teams_link='See support for documentation teams &rarr;',
  build_t='Documentation and development, in one place', build_p='Many teams need more than words: a documentation site, tooling, a marketing website, an internal tool or an app. We are developers as well as writers, so we build them, and the documentation is written alongside, so the product ships complete.', build_link='See websites and app development &rarr;',
  blog_t='Practical guides', blog_s='Short, useful reading for teams who own documentation.',
  faq_t='Questions',
  faq=[('What does “AI-native” mean for my documentation?', 'AI is part of our workflow from the first draft to consistency checks, which makes the work faster and more consistent. A human expert tests the product and checks every page, and your content is structured so that AI assistants and search engines can use it accurately too.'),
       ('We already have a documentation team. Can you work with them?', 'Yes, that is how we prefer to work. We add capacity, development and automation alongside your writers, in your tools and to your standards. Your team keeps ownership of the content.'),
       ('We are a startup with no documentation at all. Is that a problem?', 'No, it is the most common starting point. A lean set of getting-started, how-to and troubleshooting content, plus a simple home for it, usually covers what you need first.'),
       ('How is the work priced?', 'Projects are quoted individually, tool support is charged by the hour, and ongoing support can be arranged monthly. After a short conversation we will propose a scope and a price.'),
       ('Can you also build the website or app?', 'Yes. We develop custom websites, web apps and Android apps, and we write the documentation alongside, so nothing ships undocumented.')],
  contact_t='Tell us about your project', contact_s='A few lines are enough. We will reply with questions or a suggested next step.',
  svc_idx_title='Technical Writing & Documentation Services in Israel', svc_idx_desc='Technical writing, documentation websites and development, API docs, user guides, audits, AI-ready documentation, tool support and app development.',
  svc_idx_h1='Technical writing, documentation development and apps', svc_idx_lead='Everything your product needs to be understood and used: written, structured, published and maintained. Choose one service or the whole journey, on our own or alongside your team.',
  for_idx_title='Documentation for Teams, Startups and Tech Companies', for_idx_desc='Documentation services for documentation teams, startups with none, teams short on writers, and Israeli tech companies writing for global customers.',
  for_idx_h1='Documentation for teams like yours', for_idx_lead='Different teams need different starting points. Find the one closest to yours.', for_cta='Get a documentation plan',
  blog_idx_title='Documentation Guides & Articles', blog_idx_desc='Practical guides on software documentation: startups, docs-as-code, end-user checklists, AI-ready content, platforms and automation for documentation teams.',
  blog_idx_h1='Documentation guides and articles', blog_idx_lead='Practical advice on user documentation, API docs, documentation platforms, automation and preparing your content for AI.',
  about_title='About rytdocs: AI-Native Documentation & Development', about_desc='rytdocs is a documentation and development practice run by Yaacov Teller: AI-native workflows, human-checked accuracy, and work alongside documentation teams.',
  about_h1='About rytdocs', about_lead='A documentation and development practice: AI in the workflow, and a human accountable for the result.',
  about_p='rytdocs is run by Yaacov Teller. We work with software companies, startups and documentation teams that need their product explained clearly, whether that is a first set of user guides, API documentation, a help center, tooling for a documentation team, or the website or app that goes with it.',
  about_how='How we work', about_bul=['<strong>AI-native.</strong> AI is part of our daily workflow for drafting, restructuring and consistency. That makes the work faster, and it should make it less expensive for you.', '<strong>Human-checked.</strong> We use the product, test every step and check every claim. AI does not do that, and it is the part that earns your customers\' trust.', '<strong>Alongside your team.</strong> We work with documentation teams, not instead of them: in your tools, to your standards, with your writers in control of the content.', '<strong>Built for the long run.</strong> You get structured content, clear hand-over notes and a simple routine, so your documentation does not depend on us.', '<strong>Writers and developers.</strong> We can build the documentation site, the tooling, the website or the app, and write the documentation alongside it.'],
  about_tools='Tools we work with', about_tools_p='MadCap Flare, Document360 and ClickHelp, plus docs-as-code setups with Markdown, Git and static site generators. If you use something else, ask.',
  about_where='Where we work', about_where_p='We are based in Israel and work with software companies remotely, writing documentation in English.',
  about_band_h='Want to work together?', about_band_p='Tell us about your product and what you need from your documentation.', about_band_b='Contact us',
  contact_title='Contact: Start Your Documentation Project', contact_desc='Contact rytdocs to discuss documentation, a documentation website, tooling for your documentation team, or a custom website or app. Get a suggested next step.',
  contact_h1='Tell us about your project', contact_lead='Describe your product and what you need. We will reply with questions or a suggested next step.',
  contact_steps=[('You write', 'A few lines about your product and what you need.'), ('We reply', 'With questions or a suggested next step.'), ('We agree a scope', 'Price and timeline before any work starts.')],
  priv_title='Privacy Policy', priv_desc='How rytdocs.com handles your data: contact form messages, anonymous visit counts, and analytics cookies only with your consent. No advertising trackers.', priv_h1='Privacy policy', updated='Last updated: 1 December 2026',
  priv_body='''<h2>Who we are</h2><p>This website is run by rytdocs. You can contact us through the <a href="{contact}">contact form</a>.</p>
<h2>What we collect</h2><p>If you use the contact form, we receive the name, email address, company (optional) and message you type. We use them only to reply to you and to discuss work with you. We do not sell them or share them for advertising.</p>
<h2>Cookies, analytics and visit counting</h2><p>We use analytics cookies only if you accept them in the banner at the bottom of the page. If you accept, Google Analytics measures visits through Google Tag Manager. If you decline, no Google cookies are set. Cloudflare sets a few technical cookies for security and reliability, which the contact form's captcha also relies on. We do not use advertising trackers. We also count page views anonymously. When a page loads we record the page, the language, the website you came from (if any), campaign tags in the address, a rough device type and operating system, and a random visit number that your browser forgets when you close the tab. We do not record your name, email, IP address or any permanent identifier. We skip counting if your browser sends Do Not Track, and you can opt out by opening any page of this site with <code>?notrack</code> added to the address. If you pick dark or light mode, your choice is saved in your own browser (local storage) so the site remembers it. That choice is never sent to us.</p>
<h2>Services that handle data for this site</h2><ul>
<li><strong>Formspree</strong> delivers contact form messages to our email. Messages pass through their service.</li>
<li><strong>GitHub Pages</strong> hosts the website and may keep standard server logs, such as IP addresses, as part of running the service.</li>
<li><strong>Google Sheets</strong> stores the anonymous visit counts described above, in a spreadsheet that only we can open.</li>
<li><strong>Google Tag Manager and Google Analytics</strong> load and measure visits only with your consent. Google's handling of data is described in its own privacy policy.</li>
<li><strong>Cloudflare</strong> delivers the website and provides the captcha on the contact form. It sets technical cookies for security and performance.</li></ul>
<h2>Your choices</h2><p>You can ask us to show you, correct or delete anything you sent us by writing through the contact form. You can change your analytics choice at any time by clearing this site's data in your browser. The banner will then appear again.</p>
<h2>Other privacy policies</h2><p>Apps published by rytdocs have their own <a href="/app-privacy-policy/">app privacy policy</a>.</p>
<h2>Changes</h2><p>If this policy changes, we will update this page and its date.</p>''',
  terms_title='Terms of Use', terms_desc='Terms of use for rytdocs.com: how you may use the website, content and copyright, and how services are agreed in writing.', terms_h1='Terms of use',
  terms_body='''<h2>Using this website</h2><p>You are welcome to read and share this website. The content is provided for general information about rytdocs\' services and is not professional advice for your specific situation.</p>
<h2>Content and copyright</h2><p>The text, design and code of this website belong to rytdocs unless stated otherwise. You may quote short extracts with a link back to the page. Please ask before copying larger parts.</p>
<h2>No guarantees</h2><p>We work to keep this website accurate and available, but we provide it as it is, without warranties of any kind, and we are not liable for losses that arise from using it.</p>
<h2>Services</h2><p>Documentation, development and other services are provided under a separate written agreement or quote for each project. Nothing on this website is a binding offer until we agree it in writing.</p>
<h2>Links to other websites</h2><p>This website may link to other websites. We are not responsible for their content or practices.</p>
<h2>Contact</h2><p>Questions about these terms can be sent through the <a href="{contact}">contact form</a>.</p>''',
  nf_h1='Page not found', nf_p='That page does not exist, or it has moved. Try one of these instead.', nf_btn='Go to the home page',
),
'he': dict(
  lang='he', dir='rtl', locale='he_IL', pfx='/he', other='en', toggle_label='English', toggle_title='English',
  skip='דלגו לתוכן', menu='תפריט', dark='מצב כהה', home='בית', logo_aria='rytdocs, דף הבית',
  nav_services='שירותים', nav_who='למי זה מתאים', nav_blog='בלוג', nav_about='אודות', nav_contact='צור קשר',
  cookie_text='אנו משתמשים בעוגיות אנליטיקה רק בהסכמתכם.', cookie_more='מדיניות הפרטיות', cookie_accept='אישור', cookie_reject='דחייה', f_services='שירותים', f_who='למי זה מתאים', f_company='החברה', f_latest='מאמרים אחרונים', f_about='אודות', f_contact='צור קשר', f_blog='בלוג', f_privacy='פרטיות', f_terms='תנאי שימוש',
  min_read='דקות קריאה', by='מאת', learn_more='למידע נוסף', read='לקריאה', guide='מדריך', all_articles='כל המאמרים',
  included='מה כלול', who_for='למי זה מתאים', questions='שאלות', related='שירותים קשורים', more_guides='עוד מדריכים', fit='שירותים שמתאימים', how_works='איך זה עובד',
  steps=[('שיחה', 'שיחה או הודעה קצרה על המוצר ועל המטרות שלכם.'), ('הגדרת היקף', 'תוכנית, לוח זמנים ומחיר ברורים לפני שמתחילים.'), ('אספקה', 'עבודה בשלבים, עם בדיקה משותפת תוך כדי.'), ('מסירה', 'הכול מתועד, כך שהצוות שלכם יוכל להמשיך.')],
  cta_discuss='לשיחה על הפרויקט', cta_plan='לתוכנית תיעוד', cta_band_h='ספרו לנו על הפרויקט', cta_band_p='הודעה קצרה מספיקה. נחזור אליכם עם שאלות או עם הצעה לצעד הבא.', cta_band_b='נתחיל שיחה',
  form_name='שם', form_email='אימייל', form_company='חברה', form_optional='(לא חובה)', form_message='במה אתם צריכים עזרה?', form_ph='כמה שורות על המוצר, על המשתמשים ועל מה שחסר היום.', form_send='שליחת הודעה',
  form_note='אנחנו משתמשים בפרטים שלכם רק כדי לחזור אליכם. ראו את <a href="{privacy}">מדיניות הפרטיות</a>.', form_sending='שולח…', form_ok='תודה! ההודעה בדרך אלינו, ונחזור אליכם בקרוב.', form_err='מצטערים, ההודעה לא נשלחה. נסו שוב בעוד רגע.',
  home_title='rytdocs | כתיבה טכנית ותיעוד בישראל',
  home_desc='כתיבה טכנית ותיעוד בישראל: מדריכי משתמש, Help Centers, תיעוד API וכלים לחברות תוכנה ולצוותי תיעוד. מבוסס AI ובדיקה אנושית.',
  eyebrow='תיעוד ופיתוח מבוססי AI',
  h1='תיעוד מקצה לקצה למוצר שלכם, <strong>עם הצוות שלכם או בלעדיו</strong>.',
  lead='אנחנו כותבים, מארגנים ומפרסמים את התיעוד שהלקוחות שלכם מסתמכים עליו: מדריכי משתמש, Help Centers ותיעוד API. אנחנו עובדים לצד צוות התיעוד שלכם, או מכסים את הפער אם אין לכם צוות. תהליכי עבודה מבוססי AI עושים את זה מהר, ומומחים אנושיים עושים את זה נכון. אנחנו גם מפתחים את הכלים, האתרים והאפליקציות שסביב.',
  who_t='עם מי אנחנו עובדים', who_s='צוותי תיעוד, סטארטאפים וחברות תוכנה שצריכים תיעוד שהלקוחות שלהם באמת משתמשים בו.',
  proc_t='מהשאלה הראשונה ועד תיעוד מפורסם', proc_s='שותף אחד מהשיחה הראשונה ועד האתר החי.',
  proc=[('הבנה', 'שיחה קצרה על המוצר, על המשתמשים ועל מה שחסר היום.'), ('תכנון', 'היקף ברור: מה לכתוב, איפה זה יישב ובאיזה סדר.'), ('יצירה', 'נכתב במהירות של AI, נבדק במוצר, ועובר בדיקה עם הצוות שלכם.'), ('פרסום ותחזוקה', 'אונליין באתר מהיר וניתן לחיפוש, עם שגרת עדכון שתמשיך גם בלעדינו.')],
  svc_t='מה אנחנו עושים', svc_s='תיעוד, הפלטפורמות שהוא חי בהן, הכלים סביבו, והאתרים והאפליקציות שמעבר.',
  ai_t='מבוסס AI, נבדק בידי אדם', ai_p='AI שינה את הדרך שבה כותבים תיעוד, וזה אמור להוזיל את העלויות שלכם. הוא לא יודע אם שלב עובד במוצר שלכם. לכן אנחנו משתמשים ב-AI במה שהוא עושה טוב, והאנשים שלנו לוקחים אחריות על מה שהוא לא יכול:',
  ai_b=['AI מנסח, מארגן ובודק עקביות, כך שאתם משלמים על מומחיות ולא על הקלדה', 'אנחנו מריצים את המוצר ובודקים כל שלב, כך שמה שמתפרסם נכון', 'התוכן שלכם בנוי לאנשים, למנועי חיפוש ולעוזרי AI כאחד', 'אתם מקבלים הערות מסירה ברורות, כך שלעולם לא תהיו תלויים בנו'], ai_link='לתיעוד מוכן ל-AI &larr;',
  teams_t='עבודה עם צוותי תיעוד', teams_p='כבר יש לכם כותבים? אנחנו עובדים עם צוות התיעוד שלכם, לא במקומו: משאבים נוספים לגרסאות עמוסות, ועבודת הפיתוח והאוטומציה שלצוותי תיעוד כמעט אף פעם אין זמן אליה. הכותבים שלכם נשארים אחראים על התוכן.', teams_link='לתמיכה בצוותי תיעוד &larr;',
  build_t='תיעוד ופיתוח, במקום אחד', build_p='הרבה צוותים צריכים יותר ממילים: אתר תיעוד, כלים, אתר שיווקי, כלי פנימי או אפליקציה. אנחנו מפתחים וגם כותבים, אז אנחנו בונים אותם, והתיעוד נכתב לצדם, כך שהמוצר יוצא שלם.', build_link='לפיתוח אתרים ואפליקציות &larr;',
  blog_t='מדריכים מעשיים', blog_s='קריאה קצרה ושימושית לצוותים שאחראים על תיעוד.',
  faq_t='שאלות',
  faq=[('מה המשמעות של “מבוסס AI” עבור התיעוד שלי?', 'AI הוא חלק מתהליך העבודה שלנו מהטיוטה הראשונה ועד בדיקות העקביות, מה שהופך את העבודה למהירה ועקבית יותר. מומחה אנושי בודק את המוצר ואת כל עמוד, והתוכן שלכם בנוי כך שגם עוזרי AI ומנועי חיפוש יוכלו להשתמש בו בדיוק.'),
       ('כבר יש לנו צוות תיעוד. אתם יכולים לעבוד איתו?', 'כן, כך אנחנו מעדיפים לעבוד. אנחנו מוסיפים משאבים, פיתוח ואוטומציה לצד הכותבים שלכם, בכלים שלכם ולפי הסטנדרטים שלכם. הצוות שלכם נשאר אחראי על התוכן.'),
       ('אנחנו סטארטאפ בלי תיעוד בכלל. זו בעיה?', 'לא, זו נקודת ההתחלה הנפוצה ביותר. חבילה רזה של תוכן התחלה, מדריכים מעשיים ופתרון תקלות, ובית פשוט בשבילה, מכסה בדרך כלל את מה שצריך קודם.'),
       ('איך מתומחרת העבודה?', 'פרויקטים מתומחרים בנפרד, תמיכה בכלים מחויבת לפי שעה, ותמיכה שוטפת אפשר להסדיר בהסדר חודשי. אחרי שיחה קצרה נציע היקף ומחיר.'),
       ('אתם יכולים לבנות גם את האתר או האפליקציה?', 'כן. אנחנו מפתחים אתרים, אפליקציות ווב ואפליקציות אנדרואיד בהתאמה אישית, וכותבים את התיעוד לצדם, כך שדבר לא יוצא בלי תיעוד.')],
  contact_t='ספרו לנו על הפרויקט', contact_s='כמה שורות מספיקות. נחזור אליכם עם שאלות או עם הצעה לצעד הבא.',
  svc_idx_title='כתיבה טכנית ושירותי תיעוד בישראל', svc_idx_desc='כתיבה טכנית, אתרי תיעוד ופיתוח, תיעוד API, מדריכי משתמש, ביקורות, תיעוד מוכן ל-AI, תמיכה בכלים ופיתוח אפליקציות.',
  svc_idx_h1='כתיבה טכנית, פיתוח תיעוד ואפליקציות', svc_idx_lead='כל מה שהמוצר שלכם צריך כדי להיות מובן ומשומש: כתוב, מאורגן, מפורסם ומתוחזק. בחרו שירות אחד או את כל המסע, לבד או לצד הצוות שלכם.',
  for_idx_title='תיעוד לצוותים, סטארטאפים וחברות הייטק', for_idx_desc='שירותי תיעוד לצוותי תיעוד, לסטארטאפים בלי תיעוד, לצוותים שחסרים להם כותבים, ולחברות הייטק ישראליות שכותבות ללקוחות גלובליים.',
  for_idx_h1='תיעוד לצוותים כמו שלכם', for_idx_lead='לצוותים שונים יש נקודות התחלה שונות. מצאו את הקרובה ביותר לשלכם.', for_cta='לתוכנית תיעוד',
  blog_idx_title='מדריכים ומאמרים על תיעוד', blog_idx_desc='מדריכים מעשיים על תיעוד תוכנה: סטארטאפים, docs-as-code, רשימות בדיקה, תוכן מוכן ל-AI, פלטפורמות ואוטומציה לצוותי תיעוד.',
  blog_idx_h1='מדריכים ומאמרים על תיעוד', blog_idx_lead='עצות מעשיות על תיעוד למשתמשים, תיעוד API, פלטפורמות תיעוד, אוטומציה והכנת התוכן שלכם ל-AI.',
  about_title='אודות rytdocs: תיעוד ופיתוח מבוססי AI', about_desc='rytdocs היא פרקטיקה של תיעוד ופיתוח בניהולו של יעקב טלר: תהליכים מבוססי AI, דיוק שנבדק בידי אדם, ועבודה לצד צוותי תיעוד.',
  about_h1='אודות rytdocs', about_lead='פרקטיקה של תיעוד ופיתוח: AI בתהליך העבודה, ואדם אחראי על התוצאה.',
  about_p='rytdocs מנוהלת בידי יעקב טלר. אנחנו עובדים עם חברות תוכנה, סטארטאפים וצוותי תיעוד שצריכים שהמוצר שלהם יוסבר בבהירות, בין אם זו חבילה ראשונה של מדריכי משתמש, תיעוד API, Help Center, כלים לצוות תיעוד, או האתר או האפליקציה שמתלווים לכך.',
  about_how='איך אנחנו עובדים', about_bul=['<strong>מבוססי AI.</strong> AI הוא חלק מתהליך העבודה היומיומי שלנו בניסוח, בארגון מחדש ובעקביות. זה מזרז את העבודה, וזה אמור להוזיל אותה עבורכם.', '<strong>נבדק בידי אדם.</strong> אנחנו משתמשים במוצר, בודקים כל שלב ובודקים כל טענה. AI לא עושה את זה, וזה החלק שמרוויח את אמון הלקוחות שלכם.', '<strong>לצד הצוות שלכם.</strong> אנחנו עובדים עם צוותי תיעוד, לא במקומם: בכלים שלכם, לפי הסטנדרטים שלכם, כשהכותבים שלכם שולטים בתוכן.', '<strong>בנוי לטווח ארוך.</strong> אתם מקבלים תוכן מובנה, הערות מסירה ברורות ושגרה פשוטה, כך שהתיעוד שלכם לא תלוי בנו.', '<strong>כותבים ומפתחים.</strong> אנחנו יכולים לבנות את אתר התיעוד, את הכלים, את האתר או את האפליקציה, ולכתוב את התיעוד לצדם.'],
  about_tools='כלים שאנחנו עובדים איתם', about_tools_p='MadCap Flare, Document360 ו-ClickHelp, וגם מערכי docs-as-code עם Markdown, Git ו-Static Site Generators. אם אתם משתמשים במשהו אחר, שאלו.',
  about_where='איפה אנחנו עובדים', about_where_p='אנחנו יושבים בישראל ועובדים עם חברות תוכנה מרחוק, וכותבים תיעוד באנגלית.',
  about_band_h='רוצים לעבוד יחד?', about_band_p='ספרו לנו על המוצר שלכם ועל מה שאתם צריכים מהתיעוד.', about_band_b='צרו קשר',
  contact_title='צור קשר: מתחילים פרויקט תיעוד', contact_desc='צרו קשר עם rytdocs כדי לדבר על תיעוד, אתר תיעוד, כלים לצוות התיעוד שלכם, או אתר ואפליקציה בהתאמה אישית. קבלו הצעה לצעד הבא.',
  contact_h1='ספרו לנו על הפרויקט', contact_lead='תארו את המוצר שלכם ומה שאתם צריכים. נחזור אליכם עם שאלות או עם הצעה לצעד הבא.',
  contact_steps=[('אתם כותבים', 'כמה שורות על המוצר ועל מה שאתם צריכים.'), ('אנחנו עונים', 'עם שאלות או עם הצעה לצעד הבא.'), ('מסכמים היקף', 'מחיר ולוח זמנים לפני שמתחילה עבודה.')],
  priv_title='מדיניות פרטיות', priv_desc='איך rytdocs.com מטפל במידע שלכם: הודעות מטופס יצירת קשר, ספירת ביקורים אנונימית, ועוגיות אנליטיקה רק בהסכמתכם. בלי מעקב פרסומי.', priv_h1='מדיניות פרטיות', updated='עודכן לאחרונה: 1 בדצמבר 2026',
  priv_body='''<h2>מי אנחנו</h2><p>האתר הזה מנוהל בידי rytdocs. אפשר ליצור איתנו קשר דרך <a href="{contact}">טופס יצירת הקשר</a>.</p>
<h2>מה אנחנו אוספים</h2><p>אם אתם משתמשים בטופס יצירת הקשר, אנחנו מקבלים את השם, כתובת האימייל, החברה (לא חובה) וההודעה שהקלדתם. אנחנו משתמשים בהם רק כדי להשיב לכם ולדון איתכם בעבודה. אנחנו לא מוכרים אותם ולא משתפים אותם לצורכי פרסום.</p>
<h2>עוגיות, אנליטיקה וספירת ביקורים</h2><p>אנחנו משתמשים בעוגיות אנליטיקה רק אם תאשרו זאת בבאנר שבתחתית העמוד. אם תאשרו, Google Analytics מודד ביקורים דרך Google Tag Manager. אם תדחו, לא ייכנסו עוגיות של Google. Cloudflare מציבה עוגיות טכניות לצורך אבטחה ויציבות, והאימות בטופס יצירת הקשר נשען עליהן. איננו משתמשים במעקב פרסומי. בנוסף, האתר סופר צפיות בעמודים באופן אנונימי. כשעמוד נטען אנחנו רושמים את העמוד, את השפה, את האתר שממנו הגעתם (אם יש), תגיות קמפיין שבכתובת, סוג מכשיר ומערכת הפעלה בקירוב, ומספר ביקור אקראי שהדפדפן שוכח כשסוגרים את הלשונית. אנחנו לא רושמים שם, אימייל, כתובת IP או מזהה קבוע. אנחנו לא סופרים אם הדפדפן שלכם שולח Do Not Track, ואפשר לבטל את הספירה על ידי פתיחת כל עמוד באתר עם <code>?notrack</code> בסוף הכתובת. אם תבחרו מצב כהה או בהיר, הבחירה נשמרת בדפדפן שלכם (אחסון מקומי) כדי שהאתר יזכור אותה, והיא אינה נשלחת אלינו.</p>
<h2>שירותים שמטפלים במידע עבור האתר</h2><ul>
<li><strong>Formspree</strong> מעבירה את הודעות הטופס לאימייל שלנו. ההודעות עוברות דרך השירות שלהם.</li>
<li><strong>GitHub Pages</strong> מארחת את האתר ועשויה לשמור יומני שרת רגילים, כגון כתובות IP, כחלק מהפעלת השירות.</li>
<li><strong>Google Sheets</strong> שומר את ספירות הביקורים האנונימיות שתוארו למעלה, בגיליון שרק אנחנו יכולים לפתוח.</li>
<li><strong>Google Tag Manager ו-Google Analytics</strong> נטענים ומודדים ביקורים רק בהסכמתכם. אופן השימוש של Google במידע מתואר במדיניות הפרטיות שלה.</li>
<li><strong>Cloudflare</strong> מעבירה את האתר ומספקת את האימות בטופס יצירת הקשר. היא מציבה עוגיות טכניות לאבטחה וביצועים.</li></ul>
<h2>הבחירות שלכם</h2><p>אפשר לבקש מאיתנו להציג, לתקן או למחוק כל דבר ששלחתם לנו, בכתיבה דרך טופס יצירת הקשר. ניתן לשנות את הבחירה בעניין האנליטיקה בכל עת, על ידי מחיקת נתוני האתר בדפדפן. לאחר מכן הבאנר יופיע שוב.</p>
<h2>מדיניות פרטיות אחרות</h2><p>לאפליקציות שמפרסמת rytdocs יש <a href="/app-privacy-policy/">מדיניות פרטיות משלהן</a> (באנגלית).</p>
<h2>שינויים</h2><p>אם המדיניות תשתנה, נעדכן את העמוד הזה ואת התאריך שלו.</p>''',
  terms_title='תנאי שימוש', terms_desc='תנאי השימוש של rytdocs.com: איך מותר להשתמש באתר, בתוכן ובזכויות היוצרים, ואיך מסכמים שירותים בכתב.', terms_h1='תנאי שימוש',
  terms_body='''<h2>שימוש באתר</h2><p>אתם מוזמנים לקרוא ולשתף את האתר הזה. התוכן מסופק למידע כללי על השירותים של rytdocs, ואינו ייעוץ מקצועי למצב הספציפי שלכם.</p>
<h2>תוכן וזכויות יוצרים</h2><p>הטקסט, העיצוב והקוד של האתר שייכים ל-rytdocs אלא אם צוין אחרת. מותר לצטט קטעים קצרים עם קישור חזרה לעמוד. נא לבקש רשות לפני העתקת חלקים גדולים.</p>
<h2>ללא התחייבות</h2><p>אנחנו משתדלים לשמור על האתר מדויק וזמין, אבל אנחנו מספקים אותו כמות שהוא, ללא אחריות מכל סוג, ואיננו אחראים להפסדים שנובעים מהשימוש בו.</p>
<h2>שירותים</h2><p>שירותי תיעוד, פיתוח ושירותים אחרים ניתנים לפי הסכם או הצעת מחיר נפרדים לכל פרויקט. שום דבר באתר הזה אינו הצעה מחייבת עד שנסכים עליה בכתב.</p>
<h2>קישורים לאתרים אחרים</h2><p>האתר עשוי לקשר לאתרים אחרים. איננו אחראים לתוכן שלהם או לנהלים שלהם.</p>
<h2>יצירת קשר</h2><p>שאלות על התנאים האלה אפשר לשלוח דרך <a href="{contact}">טופס יצירת הקשר</a>.</p>''',
  nf_h1='העמוד לא נמצא', nf_p='העמוד הזה לא קיים, או שהועבר. נסו אחד מאלה.', nf_btn='לדף הבית',
),
}

# Section headings, labels and decorative text for the 2026 redesign (eyebrow above, heading below)
T['en'].update(
  who_h='Documentation your customers actually use', proc_e='How we work', svc_h='Documentation, and everything around it',
  teams_h='Alongside your writers, not instead of them', ai_h='AI for speed. People for the truth.',
  build_e='Documentation and development', build_h='One place for the docs and the things around them',
  blog_h='Short, useful reading', blog_s2='For teams who own documentation.', faq_h='Good to know',
  ticks=['Written by human experts', 'Tested in your product', 'Websites and apps too'],
  chips=['AI draft', 'Human-checked', 'Fast, searchable site'],
  team_vis=[('Your writers', 'Own the content'), ('rytdocs', 'Capacity, tooling, AI'), ('Release ready', 'Your tools, your standards')],
  pipe=[('AI drafts and restructures', 'Fast, consistent first versions'), ('People test every step', 'Run in your product, so it is true'), ('Published and handed over', 'Clear notes, no dependence on us')],
  build_vis=['Docs site', 'Website', 'App'],
  f_tag='AI-native documentation and development. Written by people, tested in your product.',
)
T['he'].update(
  who_h='תיעוד שהלקוחות שלכם באמת משתמשים בו', proc_e='איך אנחנו עובדים', svc_h='תיעוד, וכל מה שמסביב',
  teams_h='לצד הכותבים שלכם, לא במקומם', ai_h='AI בשביל המהירות. אנשים בשביל הדיוק.',
  build_e='תיעוד ופיתוח', build_h='מקום אחד לתיעוד ולכל מה שסביבו',
  blog_h='קריאה קצרה ושימושית', blog_s2='לצוותים שאחראים על תיעוד.', faq_h='טוב לדעת',
  ticks=['נכתב בידי מומחים', 'נבדק במוצר שלכם', 'גם אתרים ואפליקציות'],
  chips=['טיוטת AI', 'נבדק בידי אדם', 'אתר מהיר עם חיפוש'],
  team_vis=[('הכותבים שלכם', 'אחראים על התוכן'), ('rytdocs', 'משאבים, כלים, AI'), ('מוכן לגרסה', 'הכלים והסטנדרטים שלכם')],
  pipe=[('AI מנסח ומארגן', 'גרסאות ראשונות מהירות ועקביות'), ('אנשים בודקים כל שלב', 'מורץ במוצר שלכם, כדי שיהיה נכון'), ('מתפרסם ונמסר', 'הערות ברורות, בלי תלות בנו')],
  build_vis=['אתר תיעוד', 'אתר', 'אפליקציה'],
  f_tag='תיעוד ופיתוח מבוססי AI. נכתב בידי אנשים, נבדק במוצר שלכם.',
)
