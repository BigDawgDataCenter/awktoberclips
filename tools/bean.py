"""The angry bean's room (the scene that shows while the stream is live). bean.js moves it, site.css paints it."""
INK='#160b2c'
S=f'stroke="{INK}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
def arm(cls,d,hx,hy): # outline, then the green on top, then a fist
  return (f'<g class="arm {cls}"><path d="{d}" fill="none" stroke="{INK}" stroke-width="38" stroke-linecap="round"/><path class="skin-s" d="{d}" fill="none" stroke-width="22" stroke-linecap="round"/>'
          f'<circle class="skin" cx="{hx}" cy="{hy}" r="21" {S}/></g>')
BEAN=f'''<svg class="beanguy" id="beanguy" viewBox="0 0 430 430" data-mood="type" data-mad="0" role="img" aria-label="A cartoon green bean, very angry, hammering on a keyboard">
<g class="chair"><path d="M52 430 C40 330 38 240 58 176 Q66 150 100 150 H196 Q226 150 228 182 V430Z" fill="#2c1740" {S}/><path d="M84 430 C74 340 74 260 86 190 M198 184 V430" fill="none" stroke="#e8246a" stroke-width="13"/></g>
<g class="puffs" fill="#fff"><circle cx="118" cy="66" r="17"/><circle cx="92" cy="46" r="12"/><circle cx="306" cy="52" r="17"/><circle cx="334" cy="34" r="12"/></g>
<g class="body">
<path d="M222 52 C214 30 222 10 250 4 C244 18 246 30 252 46" fill="#4f8f2b" {S}/><path d="M218 52 C196 44 182 28 184 12 C206 12 226 26 238 48" fill="#67a93a" {S}/>
<g class="up legs"><path d="M186 380V424M238 380V424" fill="none" stroke="{INK}" stroke-width="32" stroke-linecap="round"/><path class="skin-s" d="M186 380V424M238 380V424" fill="none" stroke-width="16" stroke-linecap="round"/><path d="M164 440Q164 420 186 420Q206 422 206 440Z M220 440Q220 420 242 420Q264 422 264 440Z" fill="#e8246a" {S}/></g>
<g class="up wave"><g class="w1"><path d="M108 250C70 246 44 214 40 170" fill="none" stroke="{INK}" stroke-width="38" stroke-linecap="round"/><path class="skin-s" d="M108 250C70 246 44 214 40 170" fill="none" stroke-width="22" stroke-linecap="round"/></g><g class="w2"><path d="M276 250C318 246 346 214 352 170" fill="none" stroke="{INK}" stroke-width="38" stroke-linecap="round"/><path class="skin-s" d="M276 250C318 246 346 214 352 170" fill="none" stroke-width="22" stroke-linecap="round"/></g></g>
<path class="up skin" d="M150 372C96 330 70 218 112 128C138 72 190 40 246 46C292 52 312 88 298 126C284 162 280 194 284 236C292 300 288 350 262 378C230 404 182 398 150 372Z" {S}/>
<path class="skin sit" d="M134 430 C78 350 70 218 112 128 C138 72 190 40 246 46 C292 52 312 88 298 126 C284 162 280 194 284 236 C290 300 300 360 292 430Z" {S}/>
<path d="M118 330 C98 250 104 180 134 126" fill="none" stroke="#fff" stroke-opacity=".38" stroke-width="13" stroke-linecap="round"/>
<g fill="#fff" fill-opacity=".17"><ellipse cx="196" cy="282" rx="58" ry="36"/><ellipse cx="206" cy="350" rx="56" ry="32"/></g>
<g class="eyes"><circle cx="196" cy="128" r="30" fill="#fff" {S}/><circle cx="262" cy="122" r="27" fill="#fff" {S}/><g class="pupils" fill="{INK}"><circle cx="208" cy="130" r="10"/><circle cx="273" cy="124" r="10"/></g></g>
<g class="hearts" fill="#e8246a" {S}><path d="M196 158 C160 132 160 104 180 104 Q192 104 196 116 Q200 104 212 104 C232 104 232 132 196 158Z"/><path d="M262 150 C229 126 229 99 247 99 Q258 99 262 110 Q266 99 277 99 C295 99 295 126 262 150Z"/></g>
<g class="brows" fill="none" stroke="{INK}" stroke-width="15" stroke-linecap="round"><path class="bl" d="M160 84 L214 106"/><path class="br" d="M292 78 L244 101"/></g>
<path class="m m-type" d="M200 190 L214 180 L228 192 L242 180 L256 190 L270 179" fill="none" {S}/>
<g class="m m-yell"><path d="M190 184 C206 164 262 160 278 178 C286 216 268 248 234 248 C204 248 186 218 190 184Z" fill="#5c0f2e" {S}/><path d="M204 228 Q234 204 264 226 Q252 244 234 244 Q214 244 204 228Z" fill="#ff6b8f"/><path d="M200 180 Q234 166 268 176 L264 190 Q234 180 204 192Z" fill="#fff"/></g>
<path class="m m-huh" d="M214 196 C222 184 232 206 242 194 C250 186 256 200 262 192" fill="none" {S}/>
<path class="m m-love" d="M204 178 Q236 220 268 174" fill="#5c0f2e" {S}/>
<path class="vein" d="M128 110 l14 10 m0 -14 l-4 18 m-14 2 l16 -2" fill="none" stroke="#b3132f" stroke-width="7" stroke-linecap="round"/>
</g>
<g class="board"><path d="M214 392 L408 392 L424 420 L198 420Z" fill="#453a63" {S}/><path d="M232 402 H402 M226 411 H408" stroke="#a79bd0" stroke-width="5" stroke-dasharray="11 6"/></g>
{arm('a1','M176 282 C196 330 226 350 262 372',262,374)}{arm('a2','M284 268 C322 290 346 320 352 366',352,370)}
</svg>'''
WINDOW=f'''<svg class="pane" viewBox="0 0 300 260" aria-hidden="true"><rect x="10" y="10" width="280" height="230" rx="10" fill="#1b1240" {S}/><circle cx="222" cy="72" r="30" fill="#ffe9b8"/><circle cx="210" cy="64" r="26" fill="#1b1240"/>
<g class="stars" fill="#fff"><circle cx="50" cy="52" r="3"/><circle cx="108" cy="92" r="2.4"/><circle cx="82" cy="150" r="3"/><circle cx="196" cy="140" r="2.4"/><circle cx="252" cy="160" r="3"/><circle cx="140" cy="42" r="2.6"/></g>
<g class="boo"><path d="M0 60 C-2 20 6 0 30 0 C54 0 62 22 60 60 Q50 50 42 61 Q32 50 24 61 Q12 50 0 60Z" fill="#fff" fill-opacity=".92"/><path d="M20 22v9M40 22v9" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>
<path d="M150 10V240M10 126H290" stroke="#6b3f2c" stroke-width="12"/><rect x="10" y="10" width="280" height="230" rx="10" fill="none" stroke="#6b3f2c" stroke-width="14"/><path d="M0 246H300" stroke="#8a5337" stroke-width="18" stroke-linecap="round"/></svg>'''
POSTER=f'''<svg class="poster" viewBox="0 0 200 150" aria-hidden="true"><g transform="rotate(-3 100 75)"><rect x="8" y="8" width="184" height="134" rx="4" fill="#ffeeda" {S}/><g font-family="Lilita,Figtree,sans-serif" text-anchor="middle" fill="{INK}"><text x="100" y="44" font-size="21">MEAN MESSAGES</text><text x="100" y="66" font-size="21">SENT TONIGHT</text><text x="100" y="126" font-size="58" fill="#e8246a">0</text></g></g></svg>'''
MUG=f'''<svg class="mug" viewBox="0 0 130 120" aria-hidden="true"><g class="steam" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="6" stroke-linecap="round"><path d="M40 26q-9 -10 0 -20"/><path d="M62 26q-9 -10 0 -20"/></g><path d="M92 52H108Q124 54 122 72Q118 92 90 90" fill="none" {S}/><path d="M12 38H94L88 112H18Z" fill="#e8246a" {S}/><text x="53" y="72" font-family="Lilita,Figtree,sans-serif" font-size="20" text-anchor="middle" fill="#fff">#1</text><text x="53" y="94" font-family="Lilita,Figtree,sans-serif" font-size="20" text-anchor="middle" fill="#fff">HATER</text></svg>'''
def scene(tw): return f'''<section class="bean" id="bean" aria-labelledby="bh" hidden>
  <div class="wrap bean-top"><h2 id="bh">Live now, and somebody is furious</h2><p>A very angry bean is watching the stream. It types something mean, and autocorrect has other plans.</p></div>
  <div class="room idle" id="room">
    {WINDOW}{POSTER}
    <img class="helper" id="helper" src="assets/ghost.webp" alt="" width="220" height="220" loading="lazy">
    <div class="seat">{BEAN}<div id="caps" aria-hidden="true"></div></div>
    <div class="say" id="say" aria-hidden="true" hidden></div>
    <div class="mon"><div class="scr" id="scr"></div>
      <div class="chat" aria-hidden="true"><div class="log" id="log"></div><div class="box" id="box"><span id="txt"></span><i class="caret"></i><b>autocorrected</b></div></div></div>
    <div class="desk"></div>{MUG}
  </div>
  <div class="wrap bean-keys"><button class="btn gold" id="poke" type="button">Poke the bean</button><button class="btn ghost" id="shush" type="button">Shush the bean</button><a class="btn violet" href="{tw}" target="_blank" rel="noopener">Say something nice in chat</a></div>
</section>
'''
