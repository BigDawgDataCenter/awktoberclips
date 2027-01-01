/* The top of the page: damage smoke and healing light fighting over one seam, drawn live with WebGL.
   No WebGL = the plain colors in site.css stay. Reduced motion = one still picture. Sleeps when it is off screen. */
(function () {
  'use strict';
  const $ = s => document.querySelector(s), hero = $('.hero'), cv = $('#sky'), stage = $('.stage'), ghost = $('#mascot');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const gl = cv.getContext('webgl', { alpha: false, antialias: false, powerPreference: 'low-power' });
  if (!gl) return;

  const VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  const FS = `
precision highp float;
uniform sampler2D N; uniform vec2 R; uniform float S,T,B,A,K; uniform vec2 P; uniform vec3 O1,O2; uniform vec4 H[4];
float n(vec2 p){p*=.5;vec2 i=floor(p*128.),f=fract(p*128.);f=f*f*(3.-2.*f);return texture2D(N,(i+f+.5)/128.).r;}
float no(vec2 p){return n(p/64.);}
float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<4;i++){v+=a*no(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return v/.94;}
float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*9.);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float motes(vec2 p,float sc,float sp,float seed){
  p=p*sc+vec2(sin(T*.4+p.y*3.)*.25,-T*sp);vec2 i=floor(p),f=fract(p);float r=h1(i+seed);
  vec2 c=vec2(.25+.5*h1(i+seed+3.1),.25+.5*h1(i+seed+8.7));float d=length(f-c);
  float s=.03+.05*fract(r*17.);return step(.52,r)*(smoothstep(s,0.,d)+.18*smoothstep(.24,0.,d))*(.45+.55*sin(T*(1.+3.*r)+r*40.));}
vec3 orb(vec2 p,vec3 o,vec3 c,vec3 hot,float dir,inout float cover){
  if(o.z<.02)return vec3(0.);
  vec2 v=p-o.xy;float rr=.062*o.z,r=length(v)/rr;
  float a=atan(v.y,v.x);vec3 col=c*(.30/(r*r+.55))*o.z;
  float tend=fbm(vec2(a*1.9+dir*(T*1.5-r*1.1),r*1.3-T*1.6)+40.);
  float seamA=smoothstep(3.14,2.5,abs(a));
  col+=c*pow(tend,4.)*9.*smoothstep(3.1,.9,r)*step(.9,r)*seamA;
  if(r<1.){float z=sqrt(1.-r*r);vec2 q=rot(dir*(T*1.3+2.6*(1.-r)))*(v/rr);
    float w=fbm(q*2.3+vec2(0.,T*.5)+20.);float fil=pow(1.-abs(2.*w-1.),7.);
    vec3 b=c*(.55+.8*w)+hot*fil*.95+hot*pow(1.-z,2.6)*.7+vec3(1.)*pow(max(0.,1.-length(v/rr-vec2(-.32,.38))*1.9),2.)*.8;
    float e=smoothstep(1.,.94,r);cover=max(cover,e*.93);col=mix(col,b,e);}
  return col;}
void main(){
  vec2 p=(gl_FragCoord.xy-.5*R)/S;vec2 q=p;
  vec2 v=p-P;q=P+rot(A*1.9*exp(-dot(v,v)*16.))*v;
  float flash=0.;vec3 fc=vec3(0.);
  for(int i=0;i<4;i++){vec4 b=H[i];if(b.z<1.2){vec2 u=p-b.xy;float l=length(u)+.0001,w=b.z*.95,g=exp(-pow((l-w)*13.,2.))*(1.-b.z/1.2);
    q-=u/l*g*.13;vec3 c=b.w<0.?vec3(.72,.34,1.):vec3(1.,.80,.34);
    float ray=pow(no(vec2(atan(u.y,u.x)*5.+30.,b.w*9.+50.)),3.);
    fc+=c*(g*.55+exp(-l*l*70.)*exp(-b.z*6.)*1.5+ray*2.2*exp(-l*7.)*exp(-b.z*3.5));}}
  vec2 w=vec2(fbm(q*1.7+vec2(-T*.06,T*.09)),fbm(q*1.7+vec2(5.2,1.3)+vec2(T*.07,-T*.04)));
  // the seam leans like the old diagonal and wanders
  float sx=B+p.y*.24+.11*(no(vec2(q.y*2.2-T*.35,3.))-.5)+.09*(w.x-.5);
  float d=q.x-sx;
  // decay smoke
  float f=fbm(q*2.3+2.1*w+vec2(T*.05,-T*.13)),rf=pow(1.-abs(2.*f-1.),9.);
  float deep=smoothstep(.25,.8,f);
  vec3 D=mix(vec3(.045,.012,.11),vec3(.30,.075,.62),deep);
  D+=vec3(.60,.22,1.)*rf*(.22+.55*w.y)+vec3(.85,.16,.62)*pow(w.x,5.)*1.1;
  D*=.72+.55*smoothstep(-.9,0.,d);
  // healing light: slow ribbons going up, with soft shafts
  vec2 hq=vec2(q.x*2.1,q.y*.85-T*.13);
  float h=fbm(hq+1.5*w.yx+11.),rh=pow(1.-abs(2.*h-1.),7.);
  float shaft=fbm(vec2((q.x-q.y*.35)*3.4+T*.05,q.y*.25+T*.03)+30.);
  vec3 L=mix(vec3(.50,.13,.035),vec3(.98,.47,.09),smoothstep(.2,.78,h));
  L+=vec3(1.,.74,.26)*rh*(.16+.40*w.x)+vec3(1.,.62,.20)*pow(shaft,3.)*.75;
  L*=.78+.34*smoothstep(.9,0.,d);
  float m=smoothstep(-.035,.035,d+(f-.5)*.13);
  vec3 c=mix(D,L,m);
  c+=mix(vec3(.72,.42,1.)*(motes(q,7.,.55,1.)+motes(q,13.,.8,5.)*.8),vec3(1.,.90,.55)*(motes(q,6.,.32,9.)+motes(q,11.,.45,14.)*.8),m);
  // the crackle
  float j=(no(vec2(q.y*11.,T*2.6))-.5)*.065+(no(vec2(q.y*34.,T*6.+9.))-.5)*.026;
  float fl=.72+.5*no(vec2(T*7.,1.5));
  float b1=.0042/(abs(d+j)+.0016);
  float j2=(no(vec2(q.y*7.+20.,T*1.9))-.5)*.20+(no(vec2(q.y*26.+5.,T*7.))-.5)*.05;
  float gate=smoothstep(.50,.70,no(vec2(q.y*2.2+T*.8,T*1.3+30.)));
  float b2=.0021/(abs(d+j2)+.0016)*gate;
  c+=mix(vec3(.62,.25,1.),vec3(1.,.66,.20),m)*exp(-abs(d)*10.)*.60*fl;
  c+=mix(vec3(.80,.56,1.),vec3(1.,.90,.62),m)*(b1*fl+b2)*(.8+K*.9);
  c+=fc;
  // where the pointer is, its side wakes up
  c+=mix(vec3(.42,.14,.80),vec3(.85,.46,.10),m)*A*.42*exp(-dot(v,v)*22.);
  float cov=0.;vec3 o=orb(p,O1,vec3(.50,.10,1.),vec3(.78,.40,1.),1.,cov);c=c*(1.-cov)+o;
  cov=0.;o=orb(p,O2,vec3(1.,.55,.04),vec3(1.,.80,.26),-1.,cov);c=c*(1.-cov)+o;
  c=mix(c,1.-exp(-c*1.25),.45);
  c*=1.-.22*smoothstep(.35,1.05,abs(p.y)+abs(p.x)*.25);
  gl_FragColor=vec4(c+(h1(gl_FragCoord.xy)-.5)/200.,1.);
}`;
  const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); return x; };
  const u = {};
  function build() {
  const pr = gl.createProgram();
  gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr);
  if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return false;
  gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.bindAttribLocation(pr, 0, 'a');
  gl.vertexAttribPointer(gl.getAttribLocation(pr, 'a'), 2, gl.FLOAT, false, 0, 0);
  const noise = new Uint8Array(128 * 128); let sd = 7;
  for (let i = 0; i < noise.length; i++) { sd = (sd * 16807) % 2147483647; noise[i] = (sd >> 8) & 255; }
  gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.LUMINANCE, 128, 128, 0, gl.LUMINANCE, gl.UNSIGNED_BYTE, noise);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  ['R', 'S', 'T', 'B', 'A', 'K', 'P', 'O1', 'O2', 'H'].forEach(k => { u[k] = gl.getUniformLocation(pr, k); });
  return true;
  }
  if (!build()) return;

  // everything below thinks in "units": 700 css pixels, middle of the hero = 0,0, up = plus
  const U = 700; let W = 1, H = 1, q = 1, rest = [[0, 0], [0, 0]];
  const xy = (x, y) => [(x - W / 2) / U, (H / 2 - y) / U];
  function size() {
    const r = hero.getBoundingClientRect(), s = stage.getBoundingClientRect();
    W = r.width; H = r.height;
    const most = W < 700 ? 420000 : 1000000;
    const k = Math.min(devicePixelRatio || 1, 1.5, Math.sqrt(most / (W * H))) * q;
    cv.width = Math.max(2, Math.round(W * k)); cv.height = Math.max(2, Math.round(H * k));
    gl.viewport(0, 0, cv.width, cv.height);
    const y = s.top - r.top + s.height * .5, x = s.left - r.left;
    const o = W < 700 ? .05 : .12; rest = [xy(x - s.width * o, y), xy(x + s.width * (1 + o), y)];
  }

  const ball = [0, 1].map(() => ({ x: 0, y: 0, s: 1, vx: 0, vy: 0, fly: 0, cold: 0 }));
  const booms = [0, 1, 2, 3].map(() => [0, 0, 9, 1]); let bi = 0;
  const at = { x: 0, y: 0, on: 0, a: 0 }, side = [0, 1].map(i => ({ v: 0, n: 0, shown: -1, el: $(i ? '#p-heal' : '#p-dmg') }));
  side.forEach(s => { s.num = s.el.querySelector('b'); s.bar = s.el.querySelector('u'); });
  let T = 20, B = 0, surge = 0, who = 0, crack = 0, tilt = 0;

  function boom(x, y, i) { booms[bi] = [x, y, 0, i ? 1 : -1]; bi = (bi + 1) % 4; crack = 1; }
  function charge(i, n) {
    if (surge > 0) return;
    const s = side[i]; s.v = Math.min(1, s.v + n); s.n += Math.round(n * 1400);
    if (s.v >= 1) { surge = 2.1; who = i; side.forEach(z => { z.v = 0; }); side[i].el.classList.add('max'); boom(rest[i][0], rest[i][1], i); }
  }
  const seam = y => B + y * .24;

  function step(dt) {
    T += dt;
    at.a += ((at.on ? 1 : 0) - at.a) * Math.min(1, dt * 4);
    crack = Math.max(0, crack - dt * 1.6);
    const wide = W / U / 2 + .35;
    let goal = .035 * Math.sin(T * .5) + (side[0].v - side[1].v) * .16;
    if (surge > 0) { surge -= dt; crack = 1; goal = (who ? -1 : 1) * wide; if (surge <= 0) side[who].el.classList.remove('max'); }
    B += (goal - B) * Math.min(1, dt * (surge > 0 ? 3.2 : 2));
    booms.forEach(b => { b[2] += dt; });
    side.forEach((s, i) => {
      s.v = Math.max(0, s.v - dt * .035);
      const full = surge > 0 && who === i ? 1 : s.v;
      s.bar.style.transform = 'scaleX(' + full.toFixed(3) + ')';
      if (s.shown !== s.n) { s.shown = s.shown < 0 ? s.n : Math.min(s.n, s.shown + Math.max(1, Math.ceil((s.n - s.shown) * .16))); s.num.textContent = s.shown.toLocaleString('en-US'); }
    });
    ball.forEach((b, i) => {
      if (b.fly > 0) {
        b.fly -= dt; const k = 1 - Math.max(0, b.fly) / .3, e = k * k * (3 - 2 * k);
        b.x = b.fx + (b.tx - b.fx) * e; b.y = b.fy + (b.ty - b.fy) * e + Math.sin(k * Math.PI) * .07; b.s = 1 - .25 * k;
        if (b.fly <= 0) { boom(b.tx, b.ty, i); charge(i, .17); b.s = 0; b.x = rest[i][0]; b.y = rest[i][1]; b.vx = b.vy = 0; b.cold = .18; }
        return;
      }
      let gx = rest[i][0], gy = rest[i][1] + .018 * Math.sin(T * 2.3 + i * 2.2);
      const dx = at.x - gx, dy = at.y - gy, l = Math.hypot(dx, dy) || 1, pull = at.a * Math.min(.06, l * .25);
      gx += dx / l * pull; gy += dy / l * pull;
      b.vx += ((gx - b.x) * 60 - b.vx * 8) * dt; b.vy += ((gy - b.y) * 60 - b.vy * 8) * dt; b.x += b.vx * dt; b.y += b.vy * dt;
      if (b.cold > 0) b.cold -= dt; else b.s += ((stage.classList.contains('gone') ? 0 : surge > 0 && who === i ? 1.45 : 1) - b.s) * Math.min(1, dt * 5);
    });
    const want = at.a * Math.max(-1, Math.min(1, at.x * 1.6)); tilt += (want - tilt) * Math.min(1, dt * 5);
    ghost.style.translate = (tilt * 7).toFixed(2) + 'px ' + (Math.sin(T * 1.7) * 5).toFixed(2) + 'px';
    ghost.style.rotate = (tilt * 4 + Math.sin(T * 1.1) * .8).toFixed(2) + 'deg';
  }
  function draw() {
    gl.uniform2f(u.R, cv.width, cv.height); gl.uniform1f(u.S, cv.width / W * U); gl.uniform1f(u.T, T % 900); gl.uniform1f(u.B, B);
    gl.uniform1f(u.A, at.a); gl.uniform1f(u.K, crack); gl.uniform2f(u.P, at.x, at.y);
    gl.uniform3f(u.O1, ball[0].x, ball[0].y, ball[0].s); gl.uniform3f(u.O2, ball[1].x, ball[1].y, ball[1].s);
    gl.uniform4fv(u.H, [].concat(...booms)); gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  function home() { ball.forEach((b, i) => { b.x = rest[i][0]; b.y = rest[i][1]; }); }

  size(); home(); draw(); hero.classList.add('live');
  if (document.fonts) document.fonts.ready.then(() => { size(); home(); draw(); });
  let rs = 0; addEventListener('resize', () => { clearTimeout(rs); rs = setTimeout(() => {
    // phones fire this every time the address bar slides away; the top itself has not changed then
    const r = hero.getBoundingClientRect(); if (Math.abs(r.width - W) < 1 && Math.abs(r.height - H) < 1) return;
    size(); if (still) home(); draw(); }, 120); });
  if (still) return;
  hero.classList.add('moves');

  const place = e => { const r = hero.getBoundingClientRect(), z = xy(e.clientX - r.left, e.clientY - r.top); return z; };
  hero.addEventListener('pointermove', e => {
    const z = place(e), moved = Math.hypot(z[0] - at.x, z[1] - at.y);
    if (at.on) charge(z[0] > seam(z[1]) ? 1 : 0, Math.min(.012, moved * .035));
    at.x = z[0]; at.y = z[1]; at.on = 1;
  }, { passive: true });
  ['pointerleave', 'pointercancel'].forEach(k => hero.addEventListener(k, () => { at.on = 0; }));
  hero.addEventListener('click', e => {
    if (e.target.closest('a,button')) return;
    const z = place(e), i = z[0] > seam(z[1]) ? 1 : 0, b = ball[i];
    at.x = z[0]; at.y = z[1];
    if (b.fly > 0) return;
    b.fx = b.x; b.fy = b.y; b.tx = z[0]; b.ty = z[1]; b.s = 1; b.fly = .3;
  });

  let raf = 0, last = 0, seen = true, lost = false, slow = 0, count = 0, was = 0;
  function pace(ms) {
    if (was < 0) return;
    // fewer pixels did not make it faster (a phone in battery saving mode runs at 30 on purpose): back to sharp, and leave it
    if (was && ms > was * .93 && ms < 36) { q = 1; was = -1; size(); return; }
    if (ms > 22 && q > .45) { was = ms; q *= .8; size(); } else was = 0;
  }
  function tick(now) {
    raf = requestAnimationFrame(tick);
    const ms = now - last; last = now; if (ms <= 0) return;
    // too heavy for this device: draw fewer pixels, never fewer frames
    if (ms < 250) { slow += ms; if (++count === 40) { pace(slow / count); slow = count = 0; } }
    step(Math.min(.05, ms / 1000)); draw();
  }
  const wake = () => { const go = seen && !lost && !document.hidden; if (go && !raf) { last = performance.now(); raf = requestAnimationFrame(tick); } if (!go && raf) { cancelAnimationFrame(raf); raf = 0; } };
  new IntersectionObserver(x => { seen = x[0].isIntersecting; wake(); }).observe(hero);
  document.addEventListener('visibilitychange', wake);
  // phones take the drawing away while the page is in the background, and give it back later
  cv.addEventListener('webglcontextlost', e => { e.preventDefault(); lost = true; hero.classList.remove('live', 'moves'); wake(); });
  cv.addEventListener('webglcontextrestored', () => { if (!build()) return; lost = false; size(); draw(); hero.classList.add('live', 'moves'); wake(); });
  wake();
})();
