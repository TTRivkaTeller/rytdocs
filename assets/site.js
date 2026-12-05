/* rytdocs site script: theme toggle, mobile menu, smooth anchors, scroll effects, contact form, cookie choice. No tracking until the visitor accepts. */
(function () {
  var body = document.body;
  var saved = null; try { saved = localStorage.getItem('theme'); } catch (e) {}
  var dark = saved ? saved === 'dark' : (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches);
  var toggle = document.getElementById('themeToggle');
  function apply(on) { document.documentElement.classList.remove('pre-dark'); body.classList.toggle('dark', on); if (toggle) toggle.checked = on; }      // pre-dark only avoids a white flash while loading; once the page controls the theme it must go, or it overrides the switch
  apply(dark);
  // Captcha: Turnstile is rendered by script so its theme follows the site's own light/dark switch, not the device setting.
  function renderTurnstile() {
    if (!window.turnstile) return;
    document.querySelectorAll('.ts-box').forEach(function (el) {
      if (el.dataset.widgetId) window.turnstile.remove(el.dataset.widgetId);
      // Fixed sizes instead of 'flexible': the flexible widget sized itself from the column and clipped on the right, on phones and on desktop web.
      var size = el.clientWidth >= 300 ? 'normal' : 'compact';
      el.dataset.widgetId = window.turnstile.render(el, { sitekey: el.dataset.sitekey, size: size, theme: 'dark' });
    });
  }
  function resetTurnstile() {
    if (!window.turnstile) return;
    document.querySelectorAll('.ts-box').forEach(function (el) { if (el.dataset.widgetId) window.turnstile.reset(el.dataset.widgetId); });
  }
  // The captcha script is fetched only when the form is near the screen or a field is clicked, so pages load faster on phones.
  function loadTurnstile() {
    if (window.turnstile || loadTurnstile.started) return;
    loadTurnstile.started = true;
    var s = document.createElement('script');
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
    s.async = true; s.onload = renderTurnstile;
    document.head.appendChild(s);
  }
  if (document.querySelector('.ts-box')) {
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        if (entries.some(function (e) { return e.isIntersecting; })) { io.disconnect(); loadTurnstile(); }
      }, { rootMargin: '400px 0px' });
      document.querySelectorAll('.ts-box').forEach(function (el) { io.observe(el); });
    } else { loadTurnstile(); }
    document.querySelectorAll('form.contact-form').forEach(function (f) { f.addEventListener('focusin', loadTurnstile); });
  }
  if (toggle) toggle.addEventListener('change', function () { apply(toggle.checked); try { localStorage.setItem('theme', toggle.checked ? 'dark' : 'light'); } catch (e) {} renderTurnstile(); });

  var btn = document.getElementById('menuBtn'), nav = document.getElementById('mainNav');
  if (btn && nav) {
    btn.addEventListener('click', function () { var open = nav.classList.toggle('open'); btn.setAttribute('aria-expanded', String(open)); });
    nav.addEventListener('click', function (e) { if (e.target.tagName === 'A') { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); } });
  }

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var t = document.querySelector(a.getAttribute('href')); if (!t) return;
      e.preventDefault(); t.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block: 'start'});
      if (history.pushState) history.pushState(null, '', a.getAttribute('href'));
    });
  });

  // Contact form: validates, sends in the background (Formspree), shows a message; falls back to a normal submit if scripting fails.
  document.querySelectorAll('form.contact-form').forEach(function (form) {
    var status = form.querySelector('.form-status');
    form.addEventListener('submit', function (e) {
      if (!window.fetch) return;
      e.preventDefault();
      var email = form.querySelector('[name=email]'), msg = form.querySelector('[name=message]');
      if (!form.checkValidity()) { form.reportValidity(); return; }
      if (form.querySelector('[name=_gotcha]').value) return;                       // spam trap: a real person never fills this in
      var send = form.querySelector('button[type=submit]'); send.disabled = true; var label = send.textContent; send.textContent = form.dataset.sending || 'Sending…';
      fetch(form.action, {method: 'POST', body: new FormData(form), headers: {'Accept': 'application/json'}}).then(function (r) {
        if (!r.ok) throw new Error('bad status');
        form.reset(); document.dispatchEvent(new Event('ryt:form-sent')); status.className = 'form-status ok'; status.textContent = form.dataset.ok || 'Thank you! Your message is on its way.';
      }).catch(function () {
        status.className = 'form-status err'; status.textContent = form.dataset.err || 'Sorry, that did not send. Please try again in a moment.';
      }).then(function () { send.disabled = false; send.textContent = label; resetTurnstile(); });
    });
  });
  // Analytics: Google Tag Manager loads only after the visitor accepts. Refusing (or doing nothing) sets no Google cookies.
  var GTM_ID = 'GTM-N7H2JQHM';
  var gtmLoaded = false;
  function loadGTM() {
    if (gtmLoaded) return; gtmLoaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
    window.gtag('consent', 'default', { analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
    window.gtag('consent', 'update', { analytics_storage: 'granted' });
    window.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
    var s = document.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtm.js?id=' + GTM_ID;
    document.head.appendChild(s);
  }
  var cookieBanner = document.getElementById('cookieBanner');
  var choice = null; try { choice = localStorage.getItem('cookies'); } catch (e) {}
  if (choice === 'yes') { loadGTM(); }
  else if (choice !== 'no' && cookieBanner) { cookieBanner.hidden = false; }
  if (cookieBanner) {
    cookieBanner.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-cookie]'); if (!b) return;
      var yes = b.dataset.cookie === 'yes';
      try { localStorage.setItem('cookies', yes ? 'yes' : 'no'); } catch (err) {}
      cookieBanner.hidden = true;
      if (yes) loadGTM();
    });
  }

  // Scroll effects: the header turns frosted once you scroll, sections fade in, step tracks fill, articles show reading progress.
  var hdr = document.getElementById('hdr'), heroEl = document.querySelector('.hero, .phero');
  var tracks = [].slice.call(document.querySelectorAll('.steps')).filter(function (s) { var t = s.querySelector('.track'); return t && getComputedStyle(t).display !== 'none'; });
  var bar = document.getElementById('progress'), art = document.querySelector('article .prose');
  if ('IntersectionObserver' in window && !reduce) {
    var rio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); if (e.target.classList.contains('pipeline')) e.target.classList.add('in-view'); rio.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    document.querySelectorAll('.rv').forEach(function (el) { rio.observe(el); });
  } else {
    document.querySelectorAll('.rv').forEach(function (el) { el.classList.add('in', 'in-view'); });
  }
  var ticking = false;
  function onScroll() {
    ticking = false;
    var vh = window.innerHeight, y = window.pageYOffset;
    if (hdr) {
      var solid = !heroEl || heroEl.getBoundingClientRect().bottom < 90;
      hdr.classList.toggle('solid', solid); hdr.classList.toggle('dark', !solid && y > 10);
    }
    tracks.forEach(function (s) {
      var r = s.getBoundingClientRect(), p = reduce ? 1 : Math.min(1, Math.max(0, (vh * 0.8 - r.top) / (r.height + vh * 0.25)));
      var fill = s.querySelector('.track i'), vert = window.innerWidth <= 760, lis = s.querySelectorAll('li');
      fill.style.transform = (vert ? 'scaleY(' : 'scaleX(') + p + ')';
      for (var i = 0; i < lis.length; i++) lis[i].classList.toggle('lit', p >= (lis.length > 1 ? i / (lis.length - 1) : 0) * 0.92);
    });
    if (bar && art) {
      var a = art.getBoundingClientRect(), q = Math.min(1, Math.max(0, (vh * 0.35 - a.top) / Math.max(1, a.height - vh * 0.5)));
      bar.style.transform = 'scaleX(' + q + ')';
    }
  }
  function req() { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }
  window.addEventListener('scroll', req, { passive: true }); window.addEventListener('resize', req); onScroll();
})();
