# Awktober Clips
A fan page, made with love. Live at https://awktober.bigdaddydatacenter.com/

- `tools/build_pages.py` writes `index.html`, `privacy.html`, `404.html` and `assets/icon.svg`; run it from the repo's top folder and edit the words there. Raise `?v=` when `site.css`, `app.js` or `game.js` change.
- `clips.json` is kept by the "Refresh the clip wall" workflow from the clips channel's public feed.
- Cover card for a clip: put `covers/<video id>.jpg` (9:16) in the repo and add `"cover": "covers/<video id>.jpg"` to its line in `clips.json`. Without one the wall shows the YouTube picture.
- No scripts or styles inside pages (the browser rules in each page forbid them).
- Overwatch facts were checked on 12/31/2026: nine ranks (Emerald came in August 2026), perk names from Blizzard's Moira page.
- Dark is the only look: no light mode, no switch, no light sections, whatever the visitor's device is set to. Warm dark (plum, amber), never flat black or gray.
- `hero.js` draws the top (WebGL): damage smoke, healing light, the seam, the orbs and the two meters. Without WebGL the plain colors stay; with reduced motion it is one still picture.
- `privacy.html` says what the Cloudflare visitor log and comments are used for. Change what is logged = change that page too.
- The bean, Awktober's biggest fan (`bean.js`, drawing and words of the room in `tools/bean.py`): a live scene that exists on the page only while Awktober streams. Look at it any time with `?bean=1`. The bean is made up: never a username, never a real quote; wholesome fandom, nothing romantic or creepy; posters are our own drawings. Twitch's player must stay uncovered and at least 400 x 300 (dev.twitch.tv/docs/embed/video-and-clips). Only the front page's browser rules allow player.twitch.tv and static-cdn.jtvnw.net (the live check).
