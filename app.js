/* Fade button, the rank needle, the 365 days, and the clip wall (clips.json, kept by .github/workflows/refresh-clips.yml). */
(function () {
  'use strict';
  const $ = s => document.querySelector(s);
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Fade: gone, then back with the pixel shades dropping in.
  const stage = $('.stage'), fade = $('#fade');
  fade.addEventListener('click', () => {
    if (fade.disabled) return;
    fade.disabled = true;
    stage.classList.add('gone');
    setTimeout(() => { stage.classList.remove('gone'); stage.classList.add('up'); }, 800);
    let left = 6;
    fade.textContent = 'Fade in ' + left;
    const t = setInterval(() => {
      left--;
      if (left > 0) { fade.textContent = 'Fade in ' + left; return; }
      clearInterval(t); fade.textContent = 'Fade'; fade.disabled = false; stage.classList.remove('up');
    }, 1000);
  });

  const ranks = Array.from(document.querySelectorAll('#ranks li')), verdict = $('#verdict'), spin = $('#spin');
  const LINES = {
    0: ['Bronze. Structurally, there is nowhere to go but up.', 'Bronze. Called it. Still proud of you.'],
    7: ['GM again. Told you. Told everybody.', 'Grandmaster. Quick, close the game before it notices.'],
    8: ['CHAMPION. Clip it. Clip it. CLIP IT.']
  };
  let at = 0;
  const show = i => ranks.forEach((r, n) => r.classList.toggle('on', n === i));
  spin.addEventListener('click', () => {
    // GM or Bronze, as promised. Once in a while, Champion.
    const x = Math.random(), end = x < .12 ? 8 : x < .56 ? 7 : 0, says = LINES[end];
    const stop = () => { at = end; show(end); verdict.textContent = says[Math.floor(Math.random() * says.length)]; spin.disabled = false; };
    if (still) { stop(); return; }
    spin.disabled = true;
    verdict.textContent = 'Searching for a fair game…';
    let n = 0, dir = 1;
    const step = () => {
      at += dir;
      if (at >= 8) dir = -1; if (at <= 0) dir = 1;
      show(at); n++;
      if (n > 22 && at === end) stop(); else setTimeout(step, 45 + n * 5);
    };
    step();
  });

  // Awktober's own stream titles count the days: Dec 30, 2026 (Eastern) was day 17.
  const p = {};
  new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', year: 'numeric', month: 'numeric', day: 'numeric' })
    .formatToParts(new Date()).forEach(q => { p[q.type] = +q.value; });
  const day = Math.max(1, Math.min(365, 17 + Math.round((Date.UTC(p.year, p.month - 1, p.day) - Date.UTC(2026, 11, 30)) / 864e5)));
  const box = $('#days');
  for (let i = 1; i <= 365; i++) { const d = document.createElement('i'); if (i < day) d.className = 'past'; if (i === day) d.className = 'now'; box.appendChild(d); }
  $('#day').textContent = 'Around day ' + day + ' of 365';
  box.setAttribute('aria-label', 'Around day ' + day + ' of 365 on the road to Champion');

  // The clip wall.
  const wall = $('#wall'), more = $('#more'), STEP = 8;
  let clips = [], shown = 0;
  const img = (id, n) => 'https://i.ytimg.com/vi/' + id + '/' + n + '.jpg';
  function card(c) {
    const a = document.createElement('article'), l = document.createElement('a'), i = new Image(), h = document.createElement('h3');
    a.className = 'clip'; l.className = 'shot'; l.href = 'https://www.youtube.com/shorts/' + c.id; l.target = '_blank'; l.rel = 'noopener';
    l.setAttribute('aria-label', 'Play: ' + (c.title.replace(/[\s\u3164\u2800]/g, '') ? c.title : 'a clip with no title'));
    const plain = () => { if (!i.dataset.f) { i.dataset.f = 1; i.src = img(c.id, 'hqdefault'); } };
    i.alt = ''; i.loading = 'lazy'; i.onerror = plain; i.onload = () => { if (i.naturalWidth <= 200) plain(); };
    i.src = c.cover || img(c.id, 'oar2'); h.textContent = c.title; l.appendChild(i); a.append(l, h);
    l.addEventListener('click', e => {
      if (e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      const on = wall.querySelector('.live'); if (on) on.replaceWith(on.link);
      const b = document.createElement('div'), f = document.createElement('iframe');
      b.className = 'shot live'; b.link = l; f.title = c.title; f.allowFullscreen = true;
      f.allow = 'autoplay; encrypted-media; fullscreen; picture-in-picture'; f.referrerPolicy = 'strict-origin-when-cross-origin';
      f.src = 'https://www.youtube-nocookie.com/embed/' + c.id + '?autoplay=1&playsinline=1&rel=0';
      b.appendChild(f); l.replaceWith(b);
    });
    return a;
  }
  function add() { clips.slice(shown, shown + STEP).forEach(c => wall.appendChild(card(c))); shown += STEP; more.hidden = shown >= clips.length; }
  more.addEventListener('click', add);
  fetch('clips.json?v=' + Math.floor(Date.now() / 6e5)).then(r => r.ok ? r.json() : {}).catch(() => ({})).then(d => {
    clips = (d.clips || []).filter(c => /^[\w-]{11}$/.test(c.id || '')).sort((a, b) => String(b.date).localeCompare(String(a.date)));
    if (clips.length) { wall.textContent = ''; add(); }
  });
})();
