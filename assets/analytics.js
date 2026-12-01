/* rytdocs.com: anonymous visit counter. Sends one small message per page view (and one when the contact form is sent) to a Google Sheet that only the owners can open.
   Sent: the page, language, the website you came from (name only), campaign tags in the address (utm_*), a rough device type and operating system,
   and a random visit number that is forgotten when the tab closes. NOT sent: IP address (the receiver cannot see one), name, email, cookies, any permanent identifier.
   Skipped when the browser sends Do Not Track, on localhost, and for anyone who has opened any page of this site with ?notrack on the end. */
(function () {
  try {
    var U = 'https://script.google.com/macros/s/AKfycbwHbWHsi_5iI2fcLBXtmANmWJo4HqAZkuiVmUp30mFOFeuaIi_OmPDaD0qQg2D5N9zJ6A/exec';
    if (!U || U.indexOf('__') === 0) return;
    if (navigator.doNotTrack === '1' || window.doNotTrack === '1') return;
    if (/^(localhost|127\.|\[::1\])/.test(location.hostname)) return;
    var ls = null, ss = null; try { ls = window.localStorage; } catch (e) {} try { ss = window.sessionStorage; } catch (e) {}
    if (/[?&]notrack\b/.test(location.search) && ls) { try { ls.setItem('ryt:notrack', '1'); } catch (e) {} }
    if (ls) { try { if (ls.getItem('ryt:notrack') === '1') return; } catch (e) {} }
    var visit = '?';
    if (ss) { try { visit = ss.getItem('ryt:visit'); if (!visit) { visit = Math.random().toString(36).slice(2, 10) + Math.random().toString(36).slice(2, 6); ss.setItem('ryt:visit', visit); } } catch (e) { visit = '?'; } }
    var q = {}; (location.search || '').replace(/^\?/, '').split('&').forEach(function (kv) { var p = kv.split('='); if (p[0]) q[p[0]] = decodeURIComponent((p[1] || '').replace(/\+/g, ' ')); });
    var ref = ''; try { var h = new URL(document.referrer).hostname.replace(/^www\./, ''); if (h && h !== location.hostname.replace(/^www\./, '')) ref = h; } catch (e) {}
    var w = window.innerWidth || 1024, dev = w < 640 ? 'mobile' : w < 1024 ? 'tablet' : 'desktop';
    var ua = navigator.userAgent || '', plat = /Android/i.test(ua) ? 'Android' : /iPhone|iPad|iPod/i.test(ua) ? 'iOS' : /Windows/i.test(ua) ? 'Windows' : /Mac/i.test(ua) ? 'Mac' : /Linux/i.test(ua) ? 'Linux' : 'Other';
    function send(ev) {
      var d = {app: 'rytdocs-site', ev: ev, path: location.pathname, lang: document.documentElement.lang || '', visit: visit, ref: ref, src: q.utm_source || '', med: q.utm_medium || '', cmp: q.utm_campaign || '', dev: dev, plat: plat};
      try { fetch(U, {method: 'POST', mode: 'no-cors', keepalive: true, headers: {'Content-Type': 'text/plain'}, body: JSON.stringify(d)}).catch(function () {}); } catch (e) {}
    }
    setTimeout(function () { if (!document.hidden) send('pv'); else document.addEventListener('visibilitychange', function once() { if (!document.hidden) { document.removeEventListener('visibilitychange', once); send('pv'); } }); }, 1200);
    document.addEventListener('ryt:form-sent', function () { send('form'); });
  } catch (e) {}
})();
