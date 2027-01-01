"""The bean's superfan bedroom (the scene that shows while the stream is live). bean.js moves it, site.css paints it."""
INK='#160b2c'
S=f'stroke="{INK}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
def H(x,y,s): return f'<path d="M{x} {y}c{-30*s:.1f} {-20*s:.1f} {-26*s:.1f} {-40*s:.1f} {-12*s:.1f} {-38*s:.1f}q{9*s:.1f} 0 {12*s:.1f} {10*s:.1f}q{3*s:.1f} {-10*s:.1f} {12*s:.1f} {-10*s:.1f}c{14*s:.1f} {-2*s:.1f} {18*s:.1f} {18*s:.1f} {-12*s:.1f} {38*s:.1f}Z"/>'
SIT,UP='M134 430C78 350 70 218 112 128C138 72 190 40 246 46C292 52 312 88 298 126C284 162 280 194 284 236C290 300 300 360 292 430Z','M150 372C96 330 70 218 112 128C138 72 190 40 246 46C292 52 312 88 298 126C284 162 280 194 284 236C292 300 288 350 262 378C230 404 182 398 150 372Z'
def shirt(cls,i,d): # the bean in its homemade ghost shirt
  return (f'<g class="{cls}"><clipPath id="{i}"><path d="{d}"/></clipPath><path class="skin" d="{d}"/><g clip-path="url(#{i})"><path d="M40 262Q200 300 330 244V440H40Z" fill="#6a35cf" stroke="{INK}" stroke-width="9"/><path d="M40 286Q200 324 330 268" fill="none" stroke="#ffd23f" stroke-width="8"/>'
          f'<path d="M190 388C186 340 190 322 214 322C238 322 242 340 238 388Q230 378 222 389Q214 378 206 389Q198 378 190 388Z" fill="#fff"/><path d="M206 342v9M222 342v9" stroke="{INK}" stroke-width="6" stroke-linecap="round"/></g><path d="{d}" fill="none" {S}/></g>')
def arm(cls,d,hx,hy): # outline, then the green on top, then a fist
  return (f'<g class="arm {cls}"><path d="{d}" fill="none" stroke="{INK}" stroke-width="38" stroke-linecap="round"/><path class="skin-s" d="{d}" fill="none" stroke-width="22" stroke-linecap="round"/>'
          f'<circle class="skin" cx="{hx}" cy="{hy}" r="21" {S}/></g>')
BEAN=f'''<svg class="beanguy" id="beanguy" viewBox="0 0 430 430" data-mood="type" data-mad="0" role="img" aria-label="A cartoon green bean, a huge fan in a ghost shirt, typing as fast as it can">
<g class="chair"><path d="M52 430 C40 330 38 240 58 176 Q66 150 100 150 H196 Q226 150 228 182 V430Z" fill="#e86a9f" {S}/><path d="M84 414 C74 340 74 260 86 190" fill="none" stroke="#ffc2dc" stroke-width="13" stroke-linecap="round"/></g>
<g class="puffs" fill="#ff5c93" stroke="{INK}" stroke-width="6" stroke-linejoin="round">{H(104,84,1)}{H(70,50,.7)}{H(322,70,1)}{H(352,36,.7)}</g>
<g class="body">
<path d="M222 52 C214 30 222 10 250 4 C244 18 246 30 252 46" fill="#4f8f2b" {S}/><path d="M218 52 C196 44 182 28 184 12 C206 12 226 26 238 48" fill="#67a93a" {S}/>
<g class="up legs"><path d="M186 380V424M238 380V424" fill="none" stroke="{INK}" stroke-width="32" stroke-linecap="round"/><path class="skin-s" d="M186 380V424M238 380V424" fill="none" stroke-width="16" stroke-linecap="round"/><path d="M164 440Q164 420 186 420Q206 422 206 440Z M220 440Q220 420 242 420Q264 422 264 440Z" fill="#e8246a" {S}/></g>
<g class="up wave"><g class="w1"><path d="M108 250C70 246 44 214 40 170" fill="none" stroke="{INK}" stroke-width="38" stroke-linecap="round"/><path class="skin-s" d="M108 250C70 246 44 214 40 170" fill="none" stroke-width="22" stroke-linecap="round"/></g><g class="w2"><path d="M276 250C318 246 346 214 352 170" fill="none" stroke="{INK}" stroke-width="38" stroke-linecap="round"/><path class="skin-s" d="M276 250C318 246 346 214 352 170" fill="none" stroke-width="22" stroke-linecap="round"/><g fill="#ffd23f" {S}><path d="M322 190C310 150 312 118 328 112V46Q340 28 354 46V104C384 104 396 118 392 146C390 172 384 184 378 192Z"/></g><text x="354" y="160" font-family="Lilita,Figtree,sans-serif" font-size="34" text-anchor="middle" fill="#6a35cf">#1</text></g></g>
{shirt("up","cu",UP)}{shirt("sit","cs",SIT)}
<path d="M118 330 C98 250 104 180 134 126" fill="none" stroke="#fff" stroke-opacity=".38" stroke-width="13" stroke-linecap="round"/>
<g class="cheeks" fill="#ff5c93"><ellipse cx="166" cy="176" rx="21" ry="13"/><ellipse cx="284" cy="166" rx="13" ry="12"/></g>
<g class="bow" fill="#ff5c93" {S}><path d="M132 84C104 52 84 62 90 92C94 118 112 118 132 100Z"/><path d="M140 84C148 46 172 42 178 68C182 92 162 104 140 100Z"/><circle cx="137" cy="92" r="11" fill="#ffc2dc"/></g>
<g class="tears" fill="#8fd8ff" stroke="{INK}" stroke-width="5"><path d="M176 158q-15 24 0 30q15 -6 0 -30Z"/><path d="M284 148q-13 22 0 28q13 -6 0 -28Z"/></g>
<g class="eyes"><circle cx="196" cy="128" r="30" fill="#fff" {S}/><circle cx="262" cy="122" r="27" fill="#fff" {S}/><g class="pupils" fill="{INK}"><circle cx="208" cy="130" r="10"/><circle cx="273" cy="124" r="10"/></g></g>
<g class="hearts" fill="#e8246a" {S}><path d="M196 158 C160 132 160 104 180 104 Q192 104 196 116 Q200 104 212 104 C232 104 232 132 196 158Z"/><path d="M262 150 C229 126 229 99 247 99 Q258 99 262 110 Q266 99 277 99 C295 99 295 126 262 150Z"/></g>
<g class="brows" fill="none" stroke="{INK}" stroke-width="15" stroke-linecap="round"><path class="bl" d="M160 84 L214 106"/><path class="br" d="M292 78 L244 101"/></g>
<path class="m m-type" d="M206 180Q236 212 266 176Q236 188 206 180Z" fill="#5c0f2e" {S}/>
<g class="m m-yell"><path d="M190 184 C206 164 262 160 278 178 C286 216 268 248 234 248 C204 248 186 218 190 184Z" fill="#5c0f2e" {S}/><path d="M204 228 Q234 204 264 226 Q252 244 234 244 Q214 244 204 228Z" fill="#ff6b8f"/><path d="M200 180 Q234 166 268 176 L264 190 Q234 180 204 192Z" fill="#fff"/></g>
<path class="m m-huh" d="M214 196 C222 184 232 206 242 194 C250 186 256 200 262 192" fill="none" {S}/>
<path class="m m-love" d="M204 178 Q236 220 268 174" fill="#5c0f2e" {S}/>
</g>
<g class="board"><path d="M214 392 L408 392 L424 420 L198 420Z" fill="#453a63" {S}/><path d="M232 402 H402 M226 411 H408" stroke="#a79bd0" stroke-width="5" stroke-dasharray="11 6"/></g>
{arm('a1','M176 282 C196 330 226 350 262 372',262,374)}{arm('a2','M284 268 C322 290 346 320 352 366',352,370)}
</svg>'''
F='font-family="Lilita,Figtree,sans-serif" text-anchor="middle"'
def ghosty(x,y,s,extra=''): # a tiny drawing of our ghost: black cap, glasses, two orb hands
  return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-44 60C-50 10 -46 -40 0 -42C46 -40 50 10 44 60Q32 44 22 60Q11 46 0 60Q-11 46 -22 60Q-32 44 -44 60Z" fill="#fff" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
          f'<path d="M-46 -16C-50 -62 50 -66 46 -18C14 -28 -16 -28 -46 -16Z" fill="#2c2838" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><path d="M-46 -16C-74 -12 -78 2 -60 2C-40 2 -20 -14 2 -24Z" fill="#3d374d" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
          f'<g fill="#fff" stroke="{INK}" stroke-width="6"><rect x="-30" y="-10" width="25" height="18" rx="5"/><rect x="5" y="-10" width="25" height="18" rx="5"/></g><path d="M-11 22Q0 34 12 21" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>{extra}</g>')
ORBS='<circle cx="-72" cy="26" r="17" fill="#a24dff"/><circle cx="72" cy="26" r="17" fill="#ffd23f"/>'
TAPE='<path d="M58 2L104 -6L107 14L61 22Z" fill="#ffc2dc" fill-opacity=".85"/>'
# our own made-up posters
P1=f'''<svg class="post p1" viewBox="-8 -12 176 236" aria-hidden="true"><rect width="160" height="216" rx="5" fill="#6a35cf" {S}/><circle cx="80" cy="104" r="58" fill="#ffd23f"/>{ghosty(80,104,.95,ORBS)}<text x="80" y="36" font-size="25" fill="#fff" {F}>PAINT GHOST</text><text x="80" y="188" font-size="14.5" fill="#ffd23f" {F}>RAGE. REPEAT. TOUR</text><text x="80" y="206" font-size="13" fill="#fff" {F}>every night, until late</text>{TAPE}</svg>'''
P2=f'''<svg class="post p2" viewBox="-8 -12 176 236" aria-hidden="true"><rect width="160" height="216" rx="5" fill="#ffeeda" {S}/><text x="80" y="44" font-size="22" fill="{INK}" {F}>TIMES I</text><text x="80" y="68" font-size="18.5" fill="{INK}" {F}>PLAYED IT COOL</text><text x="80" y="160" font-size="96" fill="#e8246a" {F}>0</text><g fill="#ff5c93">{H(28,196,.5)}{H(80,200,.62)}{H(132,196,.5)}</g>{TAPE}</svg>'''
P3=f'''<svg class="post p3" viewBox="-8 -12 176 236" aria-hidden="true"><rect width="160" height="216" rx="5" fill="#ff7aa8" {S}/><circle cx="52" cy="92" r="34" fill="#a24dff" {S}/><circle cx="108" cy="92" r="34" fill="#ffd23f" {S}/><path d="M36 92a16 16 0 1 1 20 14M92 92a16 16 0 1 1 20 14" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/><text x="80" y="38" font-size="25" fill="#fff" {F}>TEAM ORB</text><text x="80" y="164" font-size="18" fill="{INK}" {F}>ROAD TO CHAMP</text><text x="80" y="192" font-size="19" fill="#fff" {F}>I AM IN THE CAR</text>{TAPE}</svg>'''
LIGHTS='<svg class="lights" viewBox="0 0 1000 70" preserveAspectRatio="none" aria-hidden="true"><path d="M0 8Q125 74 250 20T500 20T750 20T1000 8" fill="none" stroke="#160b2c" stroke-width="5" vector-effect="non-scaling-stroke"/></svg><div class="bulbs" aria-hidden="true">'+'<i></i>'*14+'</div>'
BANNER=f'''<svg class="banner" viewBox="0 0 560 84" aria-hidden="true"><path d="M4 8Q280 46 556 8" fill="none" stroke="{INK}" stroke-width="6"/>{''.join(f'<g transform="translate({40+i*60},{18+14*(1-((i-4)/4)**2):.0f}) rotate({(4-i)*1.6:.1f})"><path d="M-27 0H27L0 58Z" fill="{["#6a35cf","#ff5c93","#ffd23f"][i%3]}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><text y="25" font-size="25" fill="{"#160b2c" if i%3==2 else "#fff"}" {F}>{c}</text></g>' for i,c in enumerate("AWKTOBER"+"\u2665"))}</svg>'''
# the shrine on top of the monitor: a plush ghost, the cap on a pillow, candles, a framed picture
def candle(x,h): return f'<rect x="{x}" y="{112-h}" width="20" height="{h}" rx="4" fill="#ffe2b0" stroke="{INK}" stroke-width="6"/><path class="wick" d="M{x+10} {108-h}C{x-2} {98-h} {x+4} {90-h} {x+10} {78-h}C{x+17} {90-h} {x+22} {98-h} {x+10} {108-h}Z" fill="#ffb43b"/>'
SHRINE=f'''<svg class="shrine" viewBox="0 0 430 118" aria-hidden="true">{candle(10,40)}{candle(40,26)}{ghosty(122,62,.82,ORBS)}<g><rect x="196" y="20" width="76" height="92" rx="6" fill="#ffd23f" {S}/><rect x="209" y="33" width="50" height="66" fill="#3b1630"/><path d="M234 84C208 64 212 44 226 46Q232 47 234 54Q237 47 243 46C257 44 260 64 234 84Z" fill="#ff5c93"/></g><path d="M290 112Q284 90 306 90H366Q388 90 382 112Z" fill="#ff5c93" {S}/><path d="M302 88C298 46 372 42 370 88Q336 78 302 88Z" fill="#2c2838" {S}/><path d="M302 88C280 88 276 98 290 98C306 98 322 88 338 82Z" fill="#3d374d" {S}/>{candle(396,34)}</svg>'''
STICKERS=f'''<svg class="stickers" viewBox="0 0 190 84" aria-hidden="true"><g stroke="#fff" stroke-width="7" stroke-linejoin="round" paint-order="stroke"><g fill="#ff5c93" transform="rotate(-12 32 44)">{H(32,58,1.25)}</g><path d="M94 12L104 34L128 36L110 52L116 76L94 63L72 76L78 52L60 36L84 34Z" fill="#ffd23f" transform="rotate(10 94 44)"/></g><g transform="rotate(8 158 42)">{ghosty(158,42,.55)}</g></svg>'''
MUG=f'''<svg class="mug" viewBox="0 0 130 120" aria-hidden="true"><g class="steam" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="6" stroke-linecap="round"><path d="M40 26q-9 -10 0 -20"/><path d="M62 26q-9 -10 0 -20"/></g><path d="M92 52H108Q124 54 122 72Q118 92 90 90" fill="none" {S}/><path d="M12 38H94L88 112H18Z" fill="#ff5c93" {S}/><text x="53" y="74" font-size="24" fill="#fff" {F}>#1</text><text x="53" y="99" font-size="24" fill="#fff" {F}>FAN</text></svg>'''
def scene(tw): return f'''<section class="bean" id="bean" aria-labelledby="bh" hidden>
  <div class="wrap bean-top"><h2 id="bh">Live now, and the bean is losing it</h2><p>Awktober's biggest fan is watching. The bean tries to play it cool in chat, and autocorrect tells the truth.</p></div>
  <div class="room idle" id="room">
    {LIGHTS}{P1}{P2}{P3}{BANNER}
    <img class="helper" id="helper" src="assets/ghost.webp" alt="" width="220" height="220" loading="lazy">
    <div class="seat">{BEAN}<div id="caps" aria-hidden="true"></div></div>
    <div class="say" id="say" aria-hidden="true" hidden></div>
    <div class="mon">{SHRINE}<div class="scr" id="scr"></div>
      <div class="chat" aria-hidden="true">{STICKERS}<div class="log" id="log"></div><div class="box" id="box"><span id="txt"></span><i class="caret"></i><b>autocorrected</b></div></div></div>
    <div class="desk"></div>{MUG}
  </div>
  <div class="wrap bean-keys"><button class="btn gold" id="poke" type="button">Poke the bean</button><button class="btn ghost" id="shush" type="button">Calm the bean down</button><a class="btn violet" href="{tw}" target="_blank" rel="noopener">Say something nice in chat</a></div>
</section>
'''
