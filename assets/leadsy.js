/* Leadsy website visitor identification (leadsy.ai).

   AB_CONFIG.leadsyPid (assets/config.js) is the Leadsy pixel ID. This file adds Leadsy's own tag, the same element as
   its snippet (<script id="vtag-ai-js" async src="https://r2.leadsy.ai/tag.js" data-pid=... data-version=...>), with
   the pixel ID also in the address the way Leadsy's GoHighLevel snippet carries it. Empty ID = nothing loads.

   It is included on the same pages as the Google tag (every page that includes assets/gads.js: /vg and its sitelink
   copies, the home page, the paid landing pages, /fit-check, /qualified, the /L1 funnel, the blog). Not on /contact,
   /about, /privacy, /terms, /not-a-fit or /booked (its address carries the booker's name and email).

   The tag never starts (the same rules as assets/gads.js and assets/li.js):
   - when the browser sends a Global Privacy Control signal;
   - when a page sets window.AB_ADS_OFF = true;
   - at an address containing "/qualified" other than the real page after its check has passed;
   - at an address that carries a person's details (a prefilled link with ?email=), or when the page before this one had
     such an address: the page address must never hand Leadsy a name, an email or a phone number.

   Included in the <head> with async and started once the page is parsed, like gads.js. */
(function () {
  'use strict';
  var started = false, VERSION = '062024';
  var EMAIL = /[^\s@\/?&=#]+@[^\s@\/?&=#]+\.[a-z]{2,}/i;
  function plain(s) { for (var i = 0, d; i < 3; i++) { try { d = decodeURIComponent(s); } catch (e) { break; } if (d === s) break; s = d; } return s; }
  function named(query) {
    var hit = false;
    try {
      new URLSearchParams(query).forEach(function (v, k) {
        var n = k.toLowerCase().replace(/[^a-z0-9]/g, '');
        if (!/^utm/.test(n) && (/email|phone/.test(n) || /^(invitee|iclosed)?(first|last|full|given|family|sur|f|l)?name$/.test(n) || /^(first|last|tel|mobile|cell)$/.test(n))) hit = true;
      });
    } catch (e) {}
    return hit;
  }
  function carries(u) {
    var h = u.hash.replace(/^#[!\/?]*/, '');
    return EMAIL.test(plain(u.pathname + ' ' + u.search + ' ' + u.hash)) || named(u.search) || (h.indexOf('=') > -1 && named(h));
  }
  function personal() {
    var here = false, before = false, r;
    try { here = carries(new URL(location.href)); } catch (e) {}
    try { r = new URL(document.referrer); before = r.origin === location.origin ? carries(r) : EMAIL.test(plain(document.referrer)); } catch (e) {}
    return here || before;
  }
  function strayQualified() {
    var where = location.href; try { where += ' ' + decodeURIComponent(location.href); } catch (e) {}
    return /\/qualified/i.test(where) && window.AB_QUALIFIED_OK !== true;
  }
  function start() {
    if (started) return; started = true;
    var C = window.AB_CONFIG || {}, pid = String(C.leadsyPid || '').trim();
    if (!/^[A-Za-z0-9]{8,}$/.test(pid) || navigator.globalPrivacyControl || window.AB_ADS_OFF || strayQualified() || personal()) return;
    if (document.getElementById('vtag-ai-js')) return;
    var b = document.createElement('script');
    b.id = 'vtag-ai-js'; b.async = true;
    b.setAttribute('data-pid', pid); b.setAttribute('data-version', VERSION);
    b.src = 'https://r2.leadsy.ai/tag.js?pid=' + encodeURIComponent(pid) + '&version=' + VERSION;
    document.head.appendChild(b);
  }
  function go() {
    if (window.AB_CONFIG) { start(); return; }
    var c = document.createElement('script'); c.src = '/assets/config.js'; c.onload = start; document.head.appendChild(c);
  }
  var nav = null; try { nav = performance.getEntriesByType('navigation')[0]; } catch (e) {}
  if (document.readyState === 'loading' || (document.readyState === 'interactive' && nav && !nav.domContentLoadedEventStart)) document.addEventListener('DOMContentLoaded', go); else go();
})();
