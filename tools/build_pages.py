import re, sys
sys.path.insert(0, 'tools')
import bean
g=["1111111111111111","1111111111111111","0112211101122111","0112111101121111","0111111001111110","0011110000111100"]
px=''.join(f'<rect x="{x*10}" y="{y*10}" width="10.3" height="10.3" fill="{"#fff" if c=="2" else "#0b0712"}"/>' for y,r in enumerate(g) for x,c in enumerate(r) if c!='0')
# The mascot is art/ghost.svg (the picked logo, 12/31). The pixel shades of the Fade button sit on top of it.
ghost=re.search(r'<svg[^>]*>(.*)</svg>',open('art/ghost.svg').read(),re.S).group(1)
# On the page the ghost is assets/ghost.webp (art/ghost.svg drawn once at 1140 px): phones would redraw its paint filters on every frame.
pic='<image href="assets/ghost.webp" x="20" y="-20" width="760" height="760"/>'
def mascot(shades=True):
  return (pic if shades else ghost)+(f'<g class="shades"><g transform="translate(252,290) rotate(-4 140 50) scale(1.8)">{px}</g></g>' if shades else '')
GHOST='<div class="doodle"><svg class="ghost-doodle" viewBox="0 -22 172 146" aria-hidden="true"><path d="M20 118 C16 70 14 12 62 10 C108 12 104 70 102 116 Q90 100 80 117 Q70 102 58 118 Q46 101 38 118 Q30 106 20 118Z" fill="#fff" stroke="#111" stroke-width="4" stroke-linejoin="round"/><path d="M46 44 v12 M74 43 v12 M44 72 Q60 88 78 70" fill="none" stroke="#111" stroke-width="5" stroke-linecap="round"/><path d="M101 74 Q118 84 134 76" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"/><path d="M129 44 L150 43 L152 92 Q140 97 128 92Z" fill="#ffe2b0" stroke="#3b1630" stroke-width="3" stroke-linejoin="round"/><path d="M131 46 q1 15 6 11 q3 -4 4 -12" fill="#fff6e2"/><path d="M140 43 v-7" stroke="#3b1630" stroke-width="3.5"/><g class="flame"><path d="M140 38 C126 30 131 14 142 -4 C146 12 156 24 140 38Z" fill="#ff9440"/><path d="M140 37 C133 31 137 22 141 13 C144 22 149 30 140 37Z" fill="#ffe27a"/></g></svg></div>'
open('assets/icon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="20 -20 760 760">{mascot(False)}</svg>\n')
M=f'<svg class="mascot" id="mascot" viewBox="20 -20 760 760" role="img" aria-label="A hand-drawn ghost in a black cap, glasses and a headset, with one purple and one gold hand">{mascot()}</svg>'
CSP="default-src 'none'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self' data: https://i.ytimg.com; connect-src 'self'; frame-src https://www.youtube-nocookie.com; object-src 'none'; base-uri 'none'; form-action 'none'"
U='https://awktober.bigdaddydatacenter.com/'
# Only the front page may show Twitch's player and ask Twitch whether the channel is live (bean.js).
CSP_HOME=CSP.replace("connect-src 'self'","connect-src 'self' https://pausebreak-control.tyler-b26.workers.dev https://static-cdn.jtvnw.net").replace('youtube-nocookie.com','youtube-nocookie.com https://player.twitch.tv')
def head(t,d,b='',csp=CSP):
  return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}og-image.jpg?v=2">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Awktober Clips, a fan page made with love">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="only dark">
<meta name="theme-color" content="#1e0c1b">
<link rel="icon" href="{b}assets/icon.svg?v=2" type="image/svg+xml">
<link rel="preload" href="{b}assets/fonts/lilita-one.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}site.css?v=7">
</head>
'''
def foot(b=''):
  return f'''<footer class="wrap">
  <p>Made with love by fans. Awktober does not run this page. Overwatch and Moira belong to Blizzard Entertainment, who also don't run this page.</p>
  <p><a href="{b or './'}">Home</a> <a href="{b}privacy.html">Privacy</a> <a href="mailto:awktoberclips@gmail.com">Contact</a></p>
  <p>Nothing you post on our channels is private. We read everything, and we look at who visits this site. <a href="{b}privacy.html">How that works</a></p>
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
open('index.html','w').write(head('Awktober Clips (Fan Page)','A fan page for Awktober, the #1 Moira. Clips made with love, and a road to Champion.',csp=CSP_HOME)+f'''<body>
<a class="skip" href="#clips">Skip to clips</a>
<div class="strip">FAN PAGE <span>made with love, not run by Awktober</span></div>
<header class="hero">
  <div class="side dmg" aria-hidden="true"></div>
  <div class="side heal" aria-hidden="true"></div>
  <canvas id="sky" aria-hidden="true"></canvas>
  <div class="pow dmg" id="p-dmg" aria-hidden="true"><span>Damage</span><b>0</b><i><u></u></i><small>Tap the purple</small></div>
  <div class="pow heal" id="p-heal" aria-hidden="true"><span>Healing</span><b>0</b><i><u></u></i><small>Tap the gold</small></div>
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
    <a class="livepill" id="livepill" href="#bean" hidden>Live now. The bean is screaming.</a>
  </div>
</header>
<main>
{bean.scene(TW)}<section class="letter" aria-labelledby="l"><div class="note">
  <h2 id="l">Dear Awktober,</h2>
  <p>You queue up. It goes badly. You say you're done. Then you queue again. That last part is why this page exists.</p>
  <p>“Overwatch. Rage. Repeat.” You wrote that. We're just here for the repeat.</p>
  <p>The clips get picked because they made us laugh with you or root for you. If one ever feels wrong, say so and it comes down.</p>
  <p class="sign">With love, your fan page :)</p>
  {GHOST}
</div></section>

<section class="wrap clips" id="clips" aria-labelledby="cl">
  <div>
    <h2 id="cl">The clips</h2>
    <p>Small pieces of very long nights. New ones land here and on YouTube at the same time.</p>
    <a class="btn violet" href="{YT}" target="_blank" rel="noopener">All of them on YouTube</a>
  </div>
  <div id="wall"><p class="soon">The first clip is still charging. It lands here and on <a href="{YT}" target="_blank" rel="noopener">YouTube</a> at the same time.</p></div>
  <button class="btn violet" id="more" type="button" hidden>Show more clips</button>
</section>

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

</main>
{foot()}<script src="hero.js?v=2" defer></script>
<script src="app.js?v=4" defer></script>
<script src="game.js?v=5" defer></script>
<script src="bean.js?v=2" defer></script>
<script src="clock.js?v=1" defer></script>
</body>
</html>
''')
open('404.html','w').write(head('Page not found · Awktober Clips','That page is not here.','/')+f'''<body><div class="strip">FAN PAGE</div><main class="wrap legal"><h1>This page used Fade</h1><p>It was here a second ago. It is somewhere behind the enemy team now.</p><p><a class="btn gold" href="/">Back to the point</a></p></main>{foot('/')}</body></html>
''')
open('privacy.html','w').write(head('Privacy · Awktober Clips','What this fan page sees when you visit or comment, in plain words.')+f'''<body><div class="strip">FAN PAGE</div><main class="wrap legal"><h1>Privacy</h1>
<p>Last updated January 1, 2027</p>
<p class="big">Nothing you post on our channels is private. We read everything. We probably won't use your comment for research, but we might, and either way you're somewhere in the matrix now.</p>
<p>This comes from the fan page, not from <a href="{TW}" target="_blank" rel="noopener">Awktober</a>. Awktober doesn't run this page, doesn't see any of this from us and has nothing to do with the research part.</p>
<h2>When you visit this site</h2>
<p>We look at who visits. The site is on GitHub Pages, behind Cloudflare, and both log visits for security. Cloudflare's log has your IP address, country, browser, and which pages you opened and when.</p>
<p>We read that log, 31 days back at most, to see what people like and who is trying to break in. We sort visits into kinds and look up which company's network they came from. We don't keep a copy of your address, unless we block it for trying to break in.</p>
<p>No accounts, no cookies of ours, no ads. The game and the damage and healing numbers run on your device and send nothing anywhere.</p>
<p>Clip pictures can come from YouTube, so Google can see that your browser asked for them. The video itself loads from YouTube only when you press play. That part is under Google's <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">privacy policy</a>.</p>
<p>The front page asks Twitch whether Awktober is live, so Twitch's picture server sees your IP address and browser, like with any picture. While the stream is on, Awktober's stream loads in Twitch's own player once you scroll to it. Twitch can then set its own cookies and see that you're watching, under Twitch's <a href="https://www.twitch.tv/p/legal/privacy-notice/" target="_blank" rel="noopener">privacy notice</a>. We get none of that. The bean is made up, and its typing never leaves your screen.</p>
<h2 id="research">When you comment: research</h2>
<p><b>What it covers.</b> Comments on Awktober Clips posts, on YouTube, X and anywhere else we post clips, from December 31, 2026 on. Kind ones count as much as cruel ones. Awktober's own stream and chat are not part of it, and neither are emails to us.</p>
<p><b>What happens today.</b> We read. Sometimes we take a screenshot of a comment to report it. No study is running, and we aren't collecting comments for one.</p>
<p><b>What has to happen first.</b> One day this may turn into a cognitive science thesis about how people watch, laugh and argue together. Before that, a school's research board has to approve it or say it doesn't need approval, and the rules of the platform you wrote on have to allow it. If one of them says no, your words stay out.</p>
<p><b>What a study would use.</b> What people say and do as a crowd, with the names taken off. If we ever want to show your words with your name on them, we ask you first. Everybody who opted out and everybody who says they're under 13 stays out.</p>
<h2>How to get out</h2>
<p>Delete your comment, or write to <a href="mailto:awktoberclips@gmail.com">awktoberclips@gmail.com</a> with your username and where you wrote it. You don't need a reason. Once the names are off we can't tell which words are yours, so sooner is better.</p>
<p>We don't sell any of it, and we don't use it for ads.</p>
<h2>The clips</h2><p>Clips come from the public stream and public Twitch clips. If you are in one and want it gone, or if you are Awktober and just don't like it, write to the same address and it comes down.</p>
<h2>Changes</h2><p>If any of this changes, this page and the date above change too.</p></main>{foot()}</body></html>
''')
