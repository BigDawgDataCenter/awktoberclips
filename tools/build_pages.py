g=["1111111111111111","1111111111111111","0112211101122111","0112111101121111","0111111001111110","0011110000111100"]
px=''.join(f'<rect x="{x*10}" y="{y*10}" width="10.3" height="10.3" fill="{"#fff" if c=="2" else "#0b0712"}"/>' for y,r in enumerate(g) for x,c in enumerate(r) if c!='0')
cap='<g transform="translate(100,5) scale(.8) translate(-100,-20)"><path d="M10 52 C6 -4 42 -40 100 -40 C158 -40 194 -4 190 52 C150 30 50 30 10 52Z" fill="#17151d" stroke="#fff" stroke-width="9" stroke-linejoin="round"/><path d="M100 -36 C78 -20 70 8 70 32 M100 -36 C122 -20 130 8 130 32" fill="none" stroke="#454150" stroke-width="4" stroke-linecap="round"/><path d="M12 50 C50 22 150 22 188 50 C202 58 206 68 198 74 C150 48 50 48 2 74 C-6 68 -2 58 12 50Z" fill="#2b2833" stroke="#fff" stroke-width="8" stroke-linejoin="round"/></g>'
band='<path d="M6 82 C-14 -22 40 -64 100 -64 C160 -64 214 -22 194 82" fill="none" stroke="#fff" stroke-width="24" stroke-linecap="round"/><path d="M6 82 C-14 -22 40 -64 100 -64 C160 -64 214 -22 194 82" fill="none" stroke="#17151d" stroke-width="12" stroke-linecap="round"/>'
cups=''.join(f'<rect x="{x}" y="50" width="30" height="58" rx="13" fill="#17151d" stroke="#fff" stroke-width="7"/><path d="M{x+15} 66 V92" stroke="#454150" stroke-width="5" stroke-linecap="round"/>' for x in (-12,182))
specs='<g fill="#fff" fill-opacity=".34" stroke="#0b0712" stroke-width="7"><rect x="38" y="64" width="54" height="38" rx="12"/><rect x="108" y="64" width="54" height="38" rx="12"/><path d="M92 78 Q100 72 108 78 M38 76 L20 72 M162 76 L180 72" fill="none"/></g><circle cx="67" cy="84" r="7" fill="#0b0712"/><circle cx="133" cy="84" r="7" fill="#0b0712"/>'
def heart(shades=True):
  return f'''<defs><linearGradient id="hg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a3c"/><stop offset="1" stop-color="#e8246a"/></linearGradient></defs>{band}<path d="M100 182 C20 122 8 92 8 60 C8 28 32 8 58 8 C78 8 92 14 100 22 C108 14 122 8 142 8 C168 8 192 28 192 60 C192 92 180 122 100 182Z" fill="url(#hg)" stroke="#fff" stroke-width="9" stroke-linejoin="round"/>{specs}<path d="M82 128 Q102 143 121 124" fill="none" stroke="#0b0712" stroke-width="7" stroke-linecap="round"/>{cap}{cups}'''+(f'<g class="shades"><g transform="translate(14,58) rotate(-4 80 30) scale(1.075)">{px}</g></g>' if shades else '')
GHOST='<svg class="ghost-doodle" viewBox="0 0 120 130" aria-hidden="true"><path d="M20 118 C16 70 14 12 62 10 C108 12 104 70 102 116 Q90 100 80 117 Q70 102 58 118 Q46 101 38 118 Q30 106 20 118Z" fill="#fff" stroke="#111" stroke-width="4" stroke-linejoin="round"/><path d="M46 44 v12 M74 43 v12 M44 72 Q60 88 78 70" fill="none" stroke="#111" stroke-width="5" stroke-linecap="round"/></svg>'
open('assets/icon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-24 -84 248 280">{heart(False)}</svg>\n')
M=f'<svg class="mascot" id="mascot" viewBox="-24 -84 248 280" role="img" aria-label="A heart in a black cap, glasses and a headset">{heart()}</svg>'
CSP="default-src 'none'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self' data: https://i.ytimg.com; connect-src 'self'; frame-src https://www.youtube-nocookie.com; object-src 'none'; base-uri 'none'; form-action 'none'"
U='https://bigdawgdatacenter.github.io/awktoberclips/'
def head(t,d,b=''):
  return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Awktober Clips, a fan page made with love">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="only dark">
<meta name="theme-color" content="#160b2c">
<link rel="icon" href="{b}assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="{b}assets/fonts/lilita-one.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}site.css?v=1">
</head>
'''
def foot(b=''):
  return f'''<footer class="wrap">
  <p>Made with love by fans. Awktober does not run this page. Overwatch and Moira belong to Blizzard Entertainment, who also don't run this page.</p>
  <p><a href="{b or './'}">Home</a> <a href="{b}privacy.html">Privacy</a> <a href="mailto:awktoberclips@gmail.com">Contact</a></p>
  <p>© 2026 Awktober Clips</p>
</footer>
'''
YT='https://www.youtube.com/@AwktoberClips'; TW='https://www.twitch.tv/ttvawktober'
ranks=['Bronze','Silver','Gold','Platinum','Emerald','Diamond','Master','Grandmaster','Champion']
rl=''.join(f'<li data-r="{i}"{" class=goal" if i==8 else ""}>{r}</li>' for i,r in enumerate(ranks))
kit=[('heal','Biotic Grasp','Left hand heals. Right hand has its own plans. Guess which one gets the workout.'),
('dmg','Biotic Orb','Throw a gold one to save the team or a purple one to feel something.'),
('fade','Fade','Gone for less than a second. Long enough to miss the whole argument.'),
('ult','Coalescence','Heals friends and melts enemies in one beam, so nobody can prove who it was for.'),
('perk','Ethical Nourishment','A real Moira perk. We did not name it. We just think about it a lot.'),
('perk','The mannequin','Emotional support duo. Never tilts, never swaps, never asks for heals.'),
('fade','Guitar Hero','On the hardest setting. For relaxation. Moira was apparently not enough finger work.'),
('ult','The black cap','Equipped every match. Stats unknown. Do not unequip.')]
kh=''.join(f'<li class="{c}"><h3>{n}</h3><p>{t}</p></li>' for c,n,t in kit)
open('index.html','w').write(head('Awktober Clips (Fan Page)','A fan page for Awktober, the #1 Moira. Clips made with love, and a road to Champion.')+f'''<body>
<a class="skip" href="#clips">Skip to clips</a>
<div class="strip">FAN PAGE <span>made with love, not run by Awktober</span></div>
<header class="hero">
  <div class="side dmg" aria-hidden="true"><b>Damage</b></div>
  <div class="side heal" aria-hidden="true"><b>Healing</b></div>
  <div class="hero-in">
    <h1>Awktober <span>Clips</span></h1>
    <div class="stage">
      <i class="orb o-dmg"></i>{M}<i class="orb o-heal"></i>
    </div>
    <p class="lead">For the #1 Moira. Healing in one hand, bad decisions in the other.</p>
    <div class="actions">
      <a class="btn gold" href="{TW}" target="_blank" rel="noopener">Watch Awktober live</a>
      <a class="btn violet" href="{YT}" target="_blank" rel="noopener">Clips on YouTube</a>
      <a class="btn violet" href="https://x.com/AwktoberClips" target="_blank" rel="noopener">X</a>
      <button class="btn ghost" id="fade" type="button">Fade</button>
    </div>
  </div>
</header>
<main>
<section class="letter" aria-labelledby="l"><div class="note">
  <h2 id="l">Dear Awktober,</h2>
  <p>You queue up. It goes badly. You say you're done. Then you queue again. That last part is why this page exists.</p>
  <p>“Overwatch. Rage. Repeat.” You wrote that. We're just here for the repeat.</p>
  <p>The clips get picked because they made us laugh with you or root for you. If one ever feels wrong, say so and it comes down.</p>
  <p class="sign">With love, your fan page :)</p>
  {GHOST}
</div></section>

<section class="road" aria-labelledby="r"><div class="wrap">
  <h2 id="r">Road to Champion</h2>
  <p class="big">“I'm either hitting GM again or <s>Diamond</s> Bronze.”</p>
  <p>That's roughly the plan, and we respect it. Spin the needle and see where tonight lands.</p>
  <ol class="ranks" id="ranks">{rl}</ol>
  <div class="spin"><button class="btn gold" id="spin" type="button">Queue one more</button><p id="verdict" role="status">The rank is a number. The queue is forever.</p></div>
  <div class="days" id="days" role="img" aria-label="365 days on the road to Champion"></div>
  <p class="daynote"><b id="day">365 days</b> to make Champion. If it doesn't happen, the deal is a move to Deadlock. Deadlock can wait.</p>
</div></section>

<section class="wrap play" aria-labelledby="g">
  <h2 id="g">Keep them alive. Or don't.</h2>
  <p>Four teammates, 45 seconds, and somehow always another Doomfist. Move with your finger, mouse or arrow keys.</p>
  <div class="arena" id="arena">
    <canvas id="c" aria-label="A small game: throw healing orbs at teammates and damage orbs at Doomfists"></canvas>
    <div class="hud" aria-hidden="true"><span class="h">Healing <b id="hh">0</b></span><span id="tt">45</span><span class="d">Damage <b id="dd">0</b></span></div>
    <div class="over" id="over"><p id="res" role="status">Your team has no idea what's coming.</p><p id="sub"></p><button class="btn gold" id="go" type="button">Queue up</button></div>
  </div>
  <div class="keys">
    <button type="button" id="k-dmg" class="k dmg" disabled>Damage orb<small>1</small></button>
    <button type="button" id="k-heal" class="k heal" disabled>Heal orb<small>2</small></button>
    <button type="button" id="k-fade" class="k fade" disabled>Fade<small>Shift</small></button>
    <button type="button" id="k-ult" class="k ult" disabled>Ult <span id="up">0%</span><small>Q</small></button>
  </div>
</section>

<section class="kit" aria-labelledby="k"><div class="wrap">
  <h2 id="k">The kit, as we understand it</h2>
  <ul>{kh}</ul>
</div></section>

<section class="wrap clips" id="clips" aria-labelledby="cl">
  <h2 id="cl">The clips</h2>
  <div id="wall"><p class="soon">The first clip is still charging. It lands here and on <a href="{YT}" target="_blank" rel="noopener">YouTube</a> at the same time.</p></div>
  <button class="btn violet" id="more" type="button" hidden>Show more clips</button>
</section>
</main>
{foot()}<script src="app.js?v=1" defer></script>
<script src="game.js?v=1" defer></script>
</body>
</html>
''')
open('404.html','w').write(head('Page not found · Awktober Clips','That page is not here.','/awktoberclips/')+f'''<body><div class="strip">FAN PAGE</div><main class="wrap legal"><h1>This page used Fade</h1><p>It was here a second ago. It is somewhere behind the enemy team now.</p><p><a class="btn gold" href="/awktoberclips/">Back to the point</a></p></main>{foot('/awktoberclips/')}</body></html>
''')
open('privacy.html','w').write(head('Privacy · Awktober Clips','What this fan page keeps about you: nothing.')+f'''<body><div class="strip">FAN PAGE</div><main class="wrap legal"><h1>Privacy</h1>
<p>Last updated December 31, 2026</p>
<p>This is a fan page for the <a href="{TW}" target="_blank" rel="noopener">Awktober</a> Twitch stream. Awktober does not run it.</p>
<h2>This website</h2><p>No accounts, no cookies of ours, no ads and no tracking. The little game runs on your device and sends nothing anywhere. The site is hosted by GitHub Pages, which sees your address the way any web host does. Clip pictures come from YouTube, and a clip only loads from YouTube when you press play. Google's <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">privacy policy</a> covers that part.</p>
<h2>The clips</h2><p>Clips come from the public stream and public Twitch clips. If you are in one and want it gone, or if you are Awktober and just don't like it, write to <a href="mailto:awktoberclips@gmail.com">awktoberclips@gmail.com</a> and it comes down.</p>
<h2>Changes</h2><p>If any of this changes, this page and the date above change too.</p></main>{foot()}</body></html>
''')
