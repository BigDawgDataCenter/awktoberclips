/* The angry bean: a whole scene that is on the page only while Awktober is live on Twitch.
   It types something mean, autocorrect sends something nice. A made-up bean: no usernames, no real quotes, ever.
   Live check: Twitch's preview picture of a channel redirects to a "404" picture when the channel is off.
   ?bean=1 shows the scene any time (to look at it while the stream is off). */
(function () {
  'use strict';
  const CHANNEL = 'ttvawktober', $ = s => document.querySelector(s);
  const scene = $('#bean'), room = $('#room'), scr = $('#scr'), log = $('#log'), txt = $('#txt'), box = $('#box'), bean = $('#beanguy'),
    say = $('#say'), helper = $('#helper'), shush = $('#shush'), poke = $('#poke'), pill = $('#livepill');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches, preview = /[?&]bean=1\b/.test(location.search);
  const pick = (a, o) => { if (!o.q || !o.q.length) o.q = a.slice().sort(() => Math.random() - .5); return o.q.pop(); };

  // [what the bean types, with the word autocorrect has a problem with in the middle, and what it becomes]
  const TYPED = [['YOUR AIM IS ', 'SOUP', 'SUPERB'], ['', 'WORST', 'BEST', ' MOIRA I HAVE EVER SEEN'], ['THIS STREAM IS ', 'TRASH', 'A TREASURE'],
    ['I ', 'HATE', 'LOVE', ' IT HERE'], ['MY GRANDMA ', 'HEALS BETTER', 'IS YOUR BIGGEST FAN'], ['YOU ARE ', 'HARDSTUCK', 'HEARTWARMING'],
    ['THAT HAT IS ', 'AWFUL', 'ICONIC'], ['EVEN THE MANNEQUIN IS ', 'EMBARRASSED', 'SO PROUD'], ['I AM ', 'LEAVING', 'STAYING ALL NIGHT'],
    ['TURN THE STREAM ', 'OFF', 'UP'], ['', 'TERRIBLE', 'INCREDIBLE', ' FADE'], ['YOU ', 'PEAKED IN BRONZE', 'PEAK EVERY NIGHT'],
    ['', 'UNINSTALL', 'NEVER UNINSTALL'], ['THIS IS SO ', 'BORING', 'COZY'], ['PLEASE ', 'STOP', 'DO NOT STOP', ' QUEUING'], ['WHAT A ', 'WASTE', 'TASTE', ' OF TIME']];
  const YELLED = [['BOOOOO!', 'BRAVOOO!'], ['ZERO HEALS!', 'SO MANY HEALS!'], ["I'M NEVER COMING BACK!", 'SEE YOU TOMORROW!'], ['YOU STINK!', 'YOU SHINE!'], ['TOUCH GRASS!', 'DRINK SOME WATER!'], ['GO TO BED!', 'ONE MORE GAME!']];
  const HUH = ['No.', "That's not what I typed.", 'Who did that?', 'UNDO. UNDO. UNDO.', 'I meant the OTHER word.', 'Stop being nice for me.', 'Who installed this?', 'I have a reputation.', 'This keyboard is broken.', 'WHY.'];
  const SLIP = ['ok that was actually a good play', 'wait this is kind of fun', 'one more game and then i hate it'];

  let on = false, seen = false, quiet = false, frame = null, mad = 0, skip = null, wake = null, loop = 0, ended = 0;
  const STOP = {}; // thrown to end a run when the stream goes off
  const going = () => on && seen && !quiet && !document.hidden;
  const update = () => { room.classList.toggle('idle', !going()); if (going() && wake) { wake(); wake = null; } };
  async function rest(ms) { const me = loop; await new Promise(r => { const t = setTimeout(r, ms); skip = () => { clearTimeout(t); r(); }; }); skip = null; while (me === loop && !going()) await new Promise(r => { wake = r; }); if (me !== loop) throw STOP; }
  const mood = m => { bean.dataset.mood = m; };
  const level = n => { mad = Math.max(0, Math.min(5, n)); bean.dataset.mad = mad; };
  const el = (t, c, s) => { const e = document.createElement(t); if (c) e.className = c; if (s) e.textContent = s; return e; };

  function key() { // a keycap leaves the keyboard for good
    if (still) return;
    const k = el('i', 'cap', 'ASDFJKL!'[Math.random() * 8 | 0]), a = $('#caps'), x = (Math.random() - .35) * 190, h = 90 + Math.random() * 130;
    a.appendChild(k);
    k.animate([{ transform: 'none', opacity: 1 }, { transform: `translate(${x * .5}px,${-h}px) rotate(${x * 2}deg)`, opacity: 1, offset: .45, easing: 'ease-in' }, { transform: `translate(${x}px,60px) rotate(${x * 5}deg)`, opacity: 0 }], { duration: 900, easing: 'ease-out' }).onfinish = () => k.remove();
  }
  function bubble(s, c) { say.className = 'say ' + c; say.textContent = s; say.hidden = false; if (!still) say.animate([{ transform: 'scale(.3) rotate(-8deg)' }, { transform: 'scale(1.1)' }, { transform: 'none' }], { duration: 260, easing: 'ease-out' }); }
  function send(s) {
    const l = el('p'), b = el('b', '', 'angry bean: '); l.append(b, s); log.appendChild(l); while (log.children.length > 4) log.firstChild.remove();
    txt.textContent = ''; box.className = 'box';
    if (!still) l.animate([{ transform: 'translateY(24px)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 220, easing: 'ease-out' });
  }
  async function keys(into, s, ms) {
    if (still) { into.textContent = s; await rest(600); return; }
    for (let i = 1; i <= s.length; i++) { into.textContent = s.slice(0, i); if (i % 4 === 0) key(); await rest(ms * (.5 + Math.random())); }
  }
  async function type() {
    const [a, bad, good, z = ''] = pick(TYPED, TYPED), w = el('span', 'w');
    say.hidden = true; mood('type'); txt.textContent = '';
    const p = el('span'), e = el('span'); txt.append(p, w, e);
    await keys(p, a, 62); await keys(w, bad, 62); await keys(e, z, 62);
    w.className = 'w bad'; await rest(620);
    mood('huh'); w.className = 'w good'; w.textContent = good; box.className = 'box fixed';
    if (!still) w.animate([{ transform: 'rotateX(90deg)' }, { transform: 'rotateX(0) scale(1.15)' }, { transform: 'none' }], { duration: 380, easing: 'ease-out' });
    await rest(1150); send(a + good + z); await rest(300); await hm();
  }
  async function hm() { level(mad + 1); mood('grr'); bubble(pick(HUH, HUH), 'mutter'); await rest(1900); say.hidden = true; }
  async function yell() { // the bean shouts it instead: a gold orb from our ghost heals the words mid-air
    const [bad, good] = pick(YELLED, YELLED);
    mood('yell'); bubble(bad, 'shout'); await rest(900);
    if (!still) {
      helper.classList.add('in'); await rest(420);
      const o = el('i', 'zap'), r = room.getBoundingClientRect(), h = helper.getBoundingClientRect(), s = say.getBoundingClientRect();
      const x0 = h.left + h.width / 2 - r.left, y0 = h.top + h.height * .45 - r.top, x1 = s.left + s.width / 2 - r.left, y1 = s.top + s.height / 2 - r.top;
      room.appendChild(o);
      await Promise.race([o.animate([{ transform: `translate(${x0}px,${y0}px) scale(.4)` }, { transform: `translate(${(x0 + x1) / 2}px,${Math.min(y0, y1) - 50}px) scale(1.1)`, easing: 'ease-in' }, { transform: `translate(${x1}px,${y1}px) scale(1)` }], { duration: 520, easing: 'ease-out' }).finished.catch(() => 0), new Promise(q => setTimeout(q, 800))]);
      o.remove();
    }
    bubble(good, 'healed'); mood('huh'); await rest(1500); helper.classList.remove('in'); await hm();
  }
  const MOVES = ['wiggle', 'spin', 'shuffle', 'hop', 'noodle', 'bow', 'dab', 'robot', 'glide', 'swing'], OOPS = ['That was a cramp.', 'I was stretching.', 'You saw nothing.', 'Legally, that was not a dance.', 'My leg fell asleep.'];
  async function dance() { // up from the desk, three moves of our own, then pretend it never happened
    say.hidden = true; txt.textContent = ''; mood('dance'); room.classList.add('party');
    for (let i = 0; i < 3; i++) {
      bean.dataset.move = pick(MOVES, MOVES);
      for (let j = 0; j < 4; j++) { const n = el('i', 'tune', '\u266A'); n.style.left = 12 + Math.random() * 60 + '%'; bean.parentNode.appendChild(n); n.animate([{ transform: 'none', opacity: 0 }, { opacity: 1, offset: .2 }, { transform: `translate(${Math.random() * 60 - 30}px,-150px) rotate(25deg)`, opacity: 0 }], { duration: 1500, easing: 'ease-out' }).onfinish = () => n.remove(); await rest(480); }
    }
    room.classList.remove('party'); delete bean.dataset.move; mood('huh'); await rest(700); bubble(pick(OOPS, OOPS), 'mutter'); await rest(1900); say.hidden = true;
  }
  async function meltdown() { // too much kindness: full red, steam, then a real compliment slips out
    mood('melt'); bubble('AAAAAAAAAAAA', 'shout'); for (let i = 0; i < 14; i++) { key(); await rest(110); }
    say.hidden = true; level(1); mood('love'); const s = pick(SLIP, SLIP);
    await keys(txt, s, 75); await rest(1300); mood('huh'); bubble('Nobody saw that.', 'mutter'); await rest(900);
    if (!still) for (let i = s.length; i >= 0; i -= 2) { txt.textContent = s.slice(0, i); await rest(24); } else txt.textContent = '';
    await rest(900); say.hidden = true;
  }
  async function run() {
    try { await rest(500); for (let n = 1, d = 0; ; n++, d++) { if (!still && d > 1 && (d > 5 || Math.random() < .28)) { await dance(); d = -1; } else if (mad >= 5) await meltdown(); else if (n % 4 === 3) await yell(); else await type(); await rest(still ? 2500 : 500); } } catch (e) { if (e !== STOP) throw e; }
  }

  // Twitch's own player: muted, never covered, never under 400 x 300 on the inside (small phones see it a touch smaller).
  function fit() { const w = scr.clientWidth, k = Math.min(1, w / 400), h = Math.max(300, Math.round(w * 9 / 16)); scr.style.height = Math.round(k < 1 ? 300 * k : h) + 'px'; if (frame) { frame.style.width = Math.max(400, w) + 'px'; frame.style.height = h + 'px'; frame.style.transform = k < 1 ? `scale(${k})` : ''; } }
  function tune() {
    if (frame || !on) return;
    frame = el('iframe'); frame.title = "Awktober's live stream on Twitch"; frame.allow = 'autoplay; fullscreen'; frame.allowFullscreen = true; frame.referrerPolicy = 'strict-origin-when-cross-origin';
    frame.src = 'https://player.twitch.tv/?channel=' + CHANNEL + '&parent=' + location.hostname + '&muted=true&autoplay=true';
    scr.appendChild(frame); fit();
  }
  const untune = () => { if (frame) { frame.remove(); frame = null; } };
  function show(live) {
    if (live === on) return;
    on = live; const below = scene.getBoundingClientRect().top < 0, was = document.documentElement.scrollHeight;
    scene.hidden = pill.hidden = !live;
    if (below && !CSS.supports('overflow-anchor', 'auto')) scrollBy({ top: document.documentElement.scrollHeight - was, behavior: 'instant' });
    if (live) { level(0); log.textContent = ''; fit(); loop++; run(); } else { loop++; untune(); helper.classList.remove('in'); room.classList.remove('party'); delete bean.dataset.move; say.hidden = true; if (skip) skip(); if (wake) { wake(); wake = null; } }
    update();
  }
  async function look() {
    if (document.hidden) return;
    if (preview) { show(true); return; }
    try {
      const r = await fetch('https://static-cdn.jtvnw.net/previews-ttv/live_user_' + CHANNEL + '-320x180.jpg?t=' + Math.floor(Date.now() / 12e4), { credentials: 'omit', referrerPolicy: 'no-referrer' });
      const live = r.ok && !r.redirected;
      show(live && Date.now() - ended > 9e5); // the picture stays up a few minutes after a stream ends
    } catch (e) { /* no answer: leave things as they are */ }
  }
  addEventListener('message', e => {
    if (!frame || e.source !== frame.contentWindow || e.origin !== 'https://player.twitch.tv' || !e.data || preview) return;
    if (e.data.namespace === 'twitch-embed' && e.data.eventName === 'offline') { ended = Date.now(); show(false); }
  });
  new IntersectionObserver(x => { seen = x[x.length - 1].isIntersecting; update(); }, { rootMargin: '-40px' }).observe(room);
  let gone = 0;
  new IntersectionObserver(x => {
    const e = x[x.length - 1]; clearTimeout(gone);
    if (e.intersectionRatio >= .5) tune();
    else if (!e.isIntersecting && matchMedia('(pointer: coarse)').matches) gone = setTimeout(untune, 6e4); // don't eat a phone's data
  }, { threshold: [0, .5] }).observe(scr);
  addEventListener('resize', fit);
  document.addEventListener('visibilitychange', () => { update(); look(); });
  shush.addEventListener('click', () => { quiet = !quiet; shush.textContent = quiet ? 'Let it type' : 'Shush the bean'; update(); });
  const prod = () => { if (quiet) shush.click(); level(mad + 1); if (!still) bean.animate([{ transform: 'none' }, { transform: 'translateY(-26px) rotate(-4deg)' }, { transform: 'none' }], { duration: 300, easing: 'ease-out' }); for (let i = 0; i < 5; i++) key(); };
  poke.addEventListener('click', prod); bean.addEventListener('pointerdown', prod);
  look(); setInterval(look, 18e4);
})();
