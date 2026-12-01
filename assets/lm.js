/* Shared report pieces for the five lead magnets. Styles in assets/lm.css. Every argument is plain text unless its
   name ends in Html; text is escaped here. */
(function (w) {
  'use strict';
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  /* The summary card that opens every report.
     o.tone: ok | mid | bad. o.line: the bottom line in one sentence. o.sub: one or two sentences under it.
     o.scores: [{ label, value, max (default 100), suffix, tone, tag, what, scale, bar (default true) }]
     o.fixes: [{ t, d }] shown as "Do these first". o.toc: [{ id, t, d }] shown as "What is in this report". */
  function summary(o) {
    var icon = { ok: '✓', mid: '!', bad: '!' }[o.tone] || '✓';
    var h = '<section class="lm-sum fade" aria-label="Summary"><div class="lm-bl ' + o.tone + '"><span class="lm-dot" aria-hidden="true">' + icon + '</span><div>' +
      '<div class="lm-kick">' + esc(o.kicker || 'The bottom line') + '</div><p class="lm-line">' + esc(o.line) + '</p>' + (o.sub ? '<p class="lm-subl">' + esc(o.sub) + '</p>' : '') + '</div></div>';
    if (o.scores && o.scores.length) {
      h += '<div class="lm-scores n' + o.scores.length + '">' + o.scores.map(function (s) {
        var max = s.max === undefined ? 100 : s.max, pct = max ? Math.max(0, Math.min(100, s.value / max * 100)) : 0;
        return '<div class="lm-score"><div class="lm-sl">' + esc(s.label) + '</div><div class="lm-sv"><b class="' + (s.tone || 'ok') + '">' + esc(s.shown !== undefined ? s.shown : s.value) + '</b>' +
          (s.suffix !== undefined ? (s.suffix ? '<small>' + esc(s.suffix) + '</small>' : '') : '<small>/ ' + max + '</small>') +
          (s.tag ? '<span class="tag ' + (s.tone || 'ok') + '">' + esc(s.tag) + '</span>' : '') + '</div>' +
          (s.bar === false ? '' : '<div class="lm-sbar"><i class="' + (s.tone || 'ok') + '" style="width:' + pct.toFixed(0) + '%"></i></div>') +
          (s.what ? '<p class="lm-sw">' + esc(s.what) + '</p>' : '') + (s.scale ? '<p class="lm-scale">' + esc(s.scale) + '</p>' : '') + '</div>';
      }).join('') + '</div>';
    }
    if ((o.fixes && o.fixes.length) || (o.toc && o.toc.length)) {
      h += '<div class="lm-two">';
      if (o.fixes && o.fixes.length) h += '<div><h4>' + esc(o.fixesTitle || 'Do these first') + '</h4><ol class="lm-fixes">' + o.fixes.map(function (f) { return '<li><b>' + esc(f.t) + '</b>' + (f.d ? '<span>' + esc(f.d) + '</span>' : '') + '</li>'; }).join('') + '</ol></div>';
      if (o.toc && o.toc.length) h += '<div><h4>What is in this report</h4><ol class="lm-toc">' + o.toc.map(function (t, i) { return '<li><a href="#' + t.id + '"><span class="lm-tn">' + (i + 1) + '</span><span><b>' + esc(t.t) + '</b><span>' + esc(t.d) + '</span></span></a></li>'; }).join('') + '</ol></div>';
      h += '</div>';
    }
    return h + '</section>';
  }
  /* Opens a numbered report section. Close it with '</section>'. whatHtml may hold <b>; everything else is escaped. */
  function sec(id, n, title, whatHtml) {
    return '<section class="sec lm-sec fade" id="' + id + '"><div class="lm-h"><span class="lm-n">' + n + '</span><div><h3>' + esc(title) + '</h3>' + (whatHtml ? '<p class="lm-what">' + whatHtml + '</p>' : '') + '</div></div>';
  }
  function next(title, intro, steps) {
    return '<section class="lm-next fade"><h3>' + esc(title) + '</h3>' + (intro ? '<p>' + esc(intro) + '</p>' : '') + '<ol class="lm-fixes">' + steps.map(function (s) { return '<li><b>' + esc(s.t) + '</b>' + (s.d ? '<span>' + esc(s.d) + '</span>' : '') + '</li>'; }).join('') + '</ol></section>';
  }
  /* Smooth jump for the "What is in this report" links, without putting a # in the address bar. */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('ol.lm-toc a'); if (!a) return;
    var t = document.getElementById(a.getAttribute('href').slice(1)); if (!t) return;
    e.preventDefault(); t.scrollIntoView({ behavior: w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
  });
  w.LM = { esc: esc, summary: summary, sec: sec, next: next };
})(window);
