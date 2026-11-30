/* Leadsy website visitor identification (leadsy.ai).

   AB_CONFIG.leadsyPid (assets/config.js) is the Leadsy pixel ID. This file adds Leadsy's own tag, the same element as
   its snippet (<script id="vtag-ai-js" async src="https://r2.leadsy.ai/tag.js" data-pid=... data-version=...>), with
   the pixel ID also in the address the way Leadsy's GoHighLevel snippet carries it. Empty ID = nothing loads.

   It is included on every page of the site (owner's decision, Nov 30, 2026), /booked, /not-a-fit, /L1/DQ/, /contact,
   /about, /privacy and /terms included. Not on the four pages that only forward elsewhere (/fit/, /fit5/, /v2/methodology,
   /v3/: the page they forward to loads it), the /preview/ design pages, or the parts in /tools/.
   On /booked the address carries the booker's name, email and booking details, and Leadsy's tag can read it: this is
   intended and disclosed in privacy.html ("Visitor identification").

   The one rule: it never starts when the browser sends a Global Privacy Control signal (the privacy policy promises it).

   Included in the <head> with async and started once the page is parsed, like gads.js. */
(function () {
  'use strict';
  var started = false, VERSION = '062024';
  function start() {
    if (started) return; started = true;
    var C = window.AB_CONFIG || {}, pid = String(C.leadsyPid || '').trim();
    if (!/^[A-Za-z0-9]{8,}$/.test(pid) || navigator.globalPrivacyControl) return;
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
