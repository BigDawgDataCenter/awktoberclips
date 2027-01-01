/* "Keep them alive": 45 seconds, four teammates, endless Doomfists. Runs only after "Queue up"; keeps and sends nothing. */
(function () {
  'use strict';
  const $ = s => document.querySelector(s), cv = $('#c'), g = cv.getContext('2d');
  const over = $('#over'), res = $('#res'), sub = $('#sub'), go = $('#go');
  const K = { dmg: $('#k-dmg'), heal: $('#k-heal'), fade: $('#k-fade'), ult: $('#k-ult') };
  const LEN = 45, CD = { dmg: 2.2, heal: 2.2, fade: 6 };
  const ASK = ['I need healing', 'heals??', 'where is our Moira', '…'];
  let W = 0, H = 0, S = null, raf = 0, last = 0;
  const R = (a, b) => a + Math.random() * (b - a), hyp = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
  const near = (from, list) => list.reduce((m, e) => !m || hyp(from, e) < hyp(from, m) ? e : m, null);

  function size() {
    const r = cv.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2);
    W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; g.setTransform(d, 0, 0, d, 0, 0);
    if (S) [S.me, S.aim, ...S.team, ...S.foes, ...S.orbs].forEach(e => { e.x = Math.min(e.x, W - 10); e.y = Math.min(e.y, H - 10); });
    if (!raf) draw();
  }
  function foe(first) {
    const side = Math.random() < .5;
    return { x: side ? -30 : W + 30, y: R(70, H - 40), hp: 100, say: first ? 0 : 1.6 };
  }
  function start() {
    S = { t: LEN, heal: 0, dmg: 0, fists: 0, lost: 0, ult: 0, beam: 0, cd: { dmg: 0, heal: 0, fade: 0 }, fade: 0, keys: {},
      me: { x: W / 2, y: H / 2 }, aim: { x: W / 2, y: H / 2 }, orbs: [],
      team: [0, 1, 2, 3].map(i => ({ x: W * (i % 2 ? .75 : .25), y: H * (i < 2 ? .32 : .75), vx: R(-22, 22), vy: R(-22, 22), hp: 100, ask: 0, dead: 0, line: ASK[i] })),
      foes: [foe(1), foe(1)] };
    over.hidden = true; last = performance.now(); raf = requestAnimationFrame(loop);
  }
  function end() {
    cancelAnimationFrame(raf); raf = 0;
    const h = Math.round(S.heal), d = Math.round(S.dmg), f = S.fists + (S.fists === 1 ? ' Doomfist' : ' Doomfists');
    res.textContent = S.lost === 0 && h >= d ? 'Everybody lived. Suspicious.' : d > h * 2 ? 'gg tank diff' : d > h ? 'DPS Moira. We saw nothing.' : 'A healer. A real one. In the wild.';
    sub.textContent = h.toLocaleString() + ' healing, ' + d.toLocaleString() + ' damage, ' + f + ' sent home and ' + S.lost + (S.lost === 1 ? ' teammate' : ' teammates') + ' who will be typing about it.';
    go.textContent = 'Queue again'; over.hidden = false; S.t = 0; buttons();
  }
  function throwOrb(kind) {
    if (!S || S.t <= 0 || S.cd[kind] > 0 || S.fade > 0) return;
    const live = kind === 'heal' ? S.team.filter(m => !m.dead).sort((a, b) => a.hp - b.hp)[0] : near(S.me, S.foes);
    const a = live ? Math.atan2(live.y - S.me.y, live.x - S.me.x) : R(0, 6.28);
    S.orbs.push({ kind, x: S.me.x, y: S.me.y, vx: Math.cos(a), vy: Math.sin(a), life: 5 });
    S.cd[kind] = CD[kind];
  }
  function fade() { if (S && S.t > 0 && S.cd.fade <= 0) { S.fade = .8; S.cd.fade = CD.fade; } }
  function ult() { if (S && S.t > 0 && S.ult >= 100) { S.ult = 0; S.beam = 4; } }

  function give(m, n) { const x = Math.min(n, 100 - m.hp); m.hp += x; S.heal += x * 12; if (!S.beam) S.ult += x * .22; }
  function hurt(f, n) { const x = Math.min(n, f.hp); f.hp -= x; S.dmg += x * 12; if (!S.beam) S.ult += x * .22; }

  function step(dt) {
    S.t -= dt; for (const k in S.cd) S.cd[k] = Math.max(0, S.cd[k] - dt);
    S.fade = Math.max(0, S.fade - dt); S.beam = Math.max(0, S.beam - dt);
    const k = S.keys, dx = (k.ArrowRight || k.d ? 1 : 0) - (k.ArrowLeft || k.a ? 1 : 0), dy = (k.ArrowDown || k.s ? 1 : 0) - (k.ArrowUp || k.w ? 1 : 0);
    if (dx || dy) { S.aim.x = S.me.x + dx * 60; S.aim.y = S.me.y + dy * 60; }
    const v = (S.fade ? 620 : 230) * dt, q = hyp(S.me, S.aim);
    if (q > 2) { const m = Math.min(1, v / q); S.me.x += (S.aim.x - S.me.x) * m; S.me.y += (S.aim.y - S.me.y) * m; }
    S.me.x = Math.max(24, Math.min(W - 24, S.me.x)); S.me.y = Math.max(64, Math.min(H - 26, S.me.y));

    S.team.forEach(m => {
      if (m.dead) { m.dead -= dt; if (m.dead <= 0) { m.dead = 0; m.hp = 70; } return; }
      m.x += m.vx * dt; m.y += m.vy * dt;
      if (m.x < 30 || m.x > W - 30) { m.vx *= -1; m.x = Math.max(30, Math.min(W - 30, m.x)); }
      if (m.y < 70 || m.y > H - 34) { m.vy *= -1; m.y = Math.max(70, Math.min(H - 34, m.y)); }
      m.ask = m.hp < 45 ? 1 : 0;
      if (m.hp <= 0) { m.dead = 4; S.lost++; }
    });
    const up = S.team.filter(m => !m.dead);
    S.foes.forEach((f, i) => {
      f.say = Math.max(0, f.say - dt);
      const m = near(f, up);
      if (m) { const d = hyp(f, m); if (d > 34) { f.x += (m.x - f.x) / d * 74 * dt; f.y += (m.y - f.y) / d * 74 * dt; } else m.hp = Math.max(0, m.hp - 17 * dt); }
      if (f.hp <= 0) { S.fists++; S.foes[i] = foe(0); }
    });
    if (S.foes.length < 3 && S.t < 28) S.foes.push(foe(0));

    S.orbs.forEach(o => {
      const list = o.kind === 'heal' ? up.filter(m => m.hp < 100) : S.foes, hit = list.filter(e => hyp(o, e) < 105);
      const sp = (hit.length ? 70 : 250) * dt;       // like the real one, an orb slows down while it has somebody to hold on to
      o.x += o.vx * sp; o.y += o.vy * sp; o.life -= dt; o.hit = hit;
      if (o.x < 16 || o.x > W - 16) { o.vx *= -1; o.x = Math.max(16, Math.min(W - 16, o.x)); }
      if (o.y < 58 || o.y > H - 16) { o.vy *= -1; o.y = Math.max(58, Math.min(H - 16, o.y)); }
      hit.forEach(e => o.kind === 'heal' ? give(e, 34 * dt) : hurt(e, 40 * dt));
    });
    S.orbs = S.orbs.filter(o => o.life > 0);
    if (S.beam) {
      const t = near(S.me, S.foes); if (t) S.ang = Math.atan2(t.y - S.me.y, t.x - S.me.x);
      const on = e => { const x = e.x - S.me.x, y = e.y - S.me.y, a = x * Math.cos(S.ang) + y * Math.sin(S.ang); return a > 0 && Math.abs(-x * Math.sin(S.ang) + y * Math.cos(S.ang)) < 42; };
      up.filter(on).forEach(m => give(m, 90 * dt)); S.foes.filter(on).forEach(f => hurt(f, 85 * dt));
    }
    S.ult = Math.min(100, S.ult);
  }

  function heart(x, y, s, fill) {
    g.beginPath(); g.moveTo(x, y + s); g.bezierCurveTo(x - s * 1.7, y - s * .1, x - s * .9, y - s * 1.3, x, y - s * .45);
    g.bezierCurveTo(x + s * .9, y - s * 1.3, x + s * 1.7, y - s * .1, x, y + s); g.fillStyle = fill; g.fill();
    g.lineWidth = 3; g.strokeStyle = '#fff'; g.stroke();
  }
  function ghost(x, y) {
    g.lineWidth = 9; g.lineCap = 'round'; g.strokeStyle = '#9a4dff'; g.beginPath(); g.moveTo(x - 17, y + 10); g.quadraticCurveTo(x - 29, y + 9, x - 31, y - 2); g.stroke();
    g.strokeStyle = '#ffd23f'; g.beginPath(); g.moveTo(x + 17, y + 10); g.quadraticCurveTo(x + 29, y + 9, x + 31, y - 2); g.stroke(); g.lineCap = 'butt';
    g.beginPath(); g.moveTo(x - 20, y + 25); g.lineTo(x - 20, y - 8); g.arc(x, y - 8, 20, Math.PI, 0); g.lineTo(x + 20, y + 25);
    for (let i = 0; i < 4; i++) g.quadraticCurveTo(x + 15 - i * 10, y + 15, x + 10 - i * 10, y + 25);
    g.closePath(); g.fillStyle = '#fff'; g.fill(); g.strokeStyle = '#160b2c'; g.lineWidth = 2.5; g.stroke();
  }
  // The fourth teammate is the mannequin: takes the hits, never asks for anything.
  function bust(x, y, dead) {
    g.fillStyle = dead ? '#777' : '#e2b594'; g.strokeStyle = '#fff'; g.lineWidth = 3;
    g.beginPath(); g.moveTo(x - 17, y + 17); g.quadraticCurveTo(x - 15, y + 5, x - 5, y + 4); g.lineTo(x + 5, y + 4); g.quadraticCurveTo(x + 15, y + 5, x + 17, y + 17); g.closePath(); g.stroke(); g.fill();
    g.beginPath(); g.ellipse(x, y - 6, 9, 12, 0, 0, 7); g.stroke(); g.fill();
  }
  function bar(x, y, hp, c) { g.fillStyle = 'rgba(0,0,0,.5)'; g.fillRect(x - 21, y, 42, 6); g.fillStyle = c; g.fillRect(x - 21, y, 42 * hp / 100, 6); }
  function say(t, x, y) {
    g.font = '700 14px Figtree,sans-serif'; const w = g.measureText(t).width + 16; x = Math.max(w / 2 + 6, Math.min(W - w / 2 - 6, x));
    g.fillStyle = '#fff'; g.beginPath(); if (g.roundRect) g.roundRect(x - w / 2, y - 18, w, 24, 8); else g.rect(x - w / 2, y - 18, w, 24); g.fill();
    g.fillStyle = '#160b2c'; g.textAlign = 'center'; g.fillText(t, x, y - 1);
  }
  function draw() {
    g.clearRect(0, 0, W, H);
    g.fillStyle = 'rgba(178,107,255,.07)'; for (let i = -H; i < W; i += 90) { g.beginPath(); g.moveTo(i, H); g.lineTo(i + H, 0); g.lineTo(i + H + 42, 0); g.lineTo(i + 42, H); g.fill(); }
    if (!S) return;
    if (S.beam) {
      g.save(); g.translate(S.me.x, S.me.y); g.rotate(S.ang); const L = W + H;
      const v = g.createLinearGradient(0, -46, 0, 46); [['0', 'rgba(162,77,255,0)'], ['.25', 'rgba(162,77,255,.75)'], ['.5', '#fff'], ['.75', 'rgba(255,200,63,.8)'], ['1', 'rgba(255,200,63,0)']].forEach(z => v.addColorStop(+z[0], z[1]));
      g.fillStyle = v; g.fillRect(0, -46, L, 92); g.lineWidth = 4;
      [['#d9b0ff', 0], ['#ffe58a', Math.PI]].forEach(z => { g.strokeStyle = z[0]; g.beginPath(); for (let i = 0; i < L; i += 8) g.lineTo(i, Math.sin(i / 26 - S.t * 16 + z[1]) * 24); g.stroke(); });
      g.restore();
    }
    S.orbs.forEach(o => {
      const c = o.kind === 'heal' ? '#ffd23f' : '#a24dff';
      (o.hit || []).forEach(e => { g.strokeStyle = c; g.lineWidth = 4; g.beginPath(); g.moveTo(o.x, o.y); g.lineTo(e.x, e.y); g.stroke(); });
      const glow = g.createRadialGradient(o.x, o.y, 3, o.x, o.y, 46), heal = o.kind === 'heal';
      glow.addColorStop(0, '#fff'); glow.addColorStop(.18, heal ? '#ffe27a' : '#cf9bff'); glow.addColorStop(.36, heal ? 'rgba(255,170,40,.55)' : 'rgba(140,50,255,.55)'); glow.addColorStop(1, 'rgba(0,0,0,0)');
      g.fillStyle = glow; g.beginPath(); g.arc(o.x, o.y, 46, 0, 7); g.fill();
      g.strokeStyle = c; g.lineWidth = 2.5; for (let i = 0; i < 3; i++) { const a = S.t * 7 + i * 2.1; g.beginPath(); g.arc(o.x, o.y, 15 + i * 4, a, a + 1.5); g.stroke(); }
    });
    S.foes.forEach(f => {
      g.fillStyle = '#8d93a8'; g.strokeStyle = '#160b2c'; g.lineWidth = 3;
      g.fillRect(f.x - 17, f.y - 10, 34, 26); g.strokeRect(f.x - 17, f.y - 10, 34, 26);
      for (let i = 0; i < 4; i++) { g.fillStyle = '#d8b24a'; g.fillRect(f.x - 19 + i * 9.7, f.y - 19, 9, 15); g.strokeRect(f.x - 19 + i * 9.7, f.y - 19, 9, 15); }
      bar(f.x, f.y + 22, f.hp, '#ff5470'); if (f.say) say('another Doomfist', f.x, f.y - 30);
    });
    S.team.forEach((m, i) => {
      g.globalAlpha = m.dead ? .22 : 1; if (i === 3) bust(m.x, m.y, m.dead); else heart(m.x, m.y, 15, m.dead ? '#777' : '#ff9fb0'); g.globalAlpha = 1;
      if (!m.dead) { bar(m.x, m.y + 20, m.hp, m.hp < 45 ? '#ff5470' : '#ffd23f'); if (m.ask) say(m.line, m.x, m.y - 26); }
    });
    g.globalAlpha = S.fade ? .3 : 1; const { x, y } = S.me;
    ghost(x, y); g.strokeStyle = '#0b0712'; g.lineWidth = 2.5; g.strokeRect(x - 14, y - 7, 11, 8); g.strokeRect(x + 3, y - 7, 11, 8);
    g.fillStyle = '#17151d'; g.fillRect(x - 27, y - 12, 7, 16); g.fillRect(x + 20, y - 12, 7, 16);
    g.fillStyle = '#17151d'; g.strokeStyle = '#fff'; g.lineWidth = 2.5; g.beginPath(); g.arc(x, y - 13, 19, Math.PI, 0); g.closePath(); g.fill(); g.stroke();
    g.beginPath(); g.rect(x - 24, y - 16, 48, 6); g.fill(); g.stroke(); g.globalAlpha = 1;
  }
  function buttons() {
    const on = S && S.t > 0;
    K.dmg.disabled = !on || S.cd.dmg > 0; K.heal.disabled = !on || S.cd.heal > 0; K.fade.disabled = !on || S.cd.fade > 0; K.ult.disabled = !on || S.ult < 100;
    if (!S) return;
    $('#up').textContent = Math.floor(S.ult) + '%'; $('#tt').textContent = Math.max(0, Math.ceil(S.t));
    $('#hh').textContent = Math.round(S.heal).toLocaleString(); $('#dd').textContent = Math.round(S.dmg).toLocaleString();
  }
  function loop(now) {
    const dt = Math.min(.05, (now - last) / 1000); last = now;
    step(dt); draw(); buttons();
    if (S.t <= 0) end(); else raf = requestAnimationFrame(loop);
  }

  go.addEventListener('click', start);
  const act = { dmg: () => throwOrb('dmg'), heal: () => throwOrb('heal'), fade, ult };
  // pointerdown, so a second finger can throw while the first one steers; click stays for keyboards and screen readers
  for (const k in K) {
    K[k].addEventListener('pointerdown', e => { if (e.button === 0) act[k](); });
    K[k].addEventListener('click', e => { if (e.detail === 0) act[k](); });
  }
  const aim = e => { if (!S) return; const r = cv.getBoundingClientRect(); S.aim.x = e.clientX - r.left; S.aim.y = e.clientY - r.top; };
  cv.addEventListener('pointerdown', aim); cv.addEventListener('pointermove', aim);
  const MAP = { 1: 'dmg', 2: 'heal', Shift: 'fade', q: 'ult' };
  addEventListener('keydown', e => {
    if (!raf || e.ctrlKey || e.metaKey || e.altKey) return;
    const k = e.key.length === 1 ? e.key.toLowerCase() : e.key;
    if (MAP[k]) { act[MAP[k]](); e.preventDefault(); }
    else if (/^(Arrow.*|[wasd])$/.test(k)) { S.keys[k] = 1; e.preventDefault(); }
  });
  addEventListener('keyup', e => { if (S) delete S.keys[e.key.length === 1 ? e.key.toLowerCase() : e.key]; });
  addEventListener('blur', () => { if (S) S.keys = {}; });
  new ResizeObserver(size).observe(cv);
})();
