# CarsHp: faceless car Shorts

This repository makes vertical car Shorts: watchable, enjoyable explainers about cars
(why a car is fast, how much it really costs, the stories behind famous models, the tricks of the
car business). Each video takes one car, part or car moment and tells it as a story that ends on a twist.
Read this file before starting any new video, and follow it without asking the person to explain the
workflow or the rules again.

**Scope:** cars only. Finance and money-psychology videos live in a separate repository
(`silencator/Arian`); don't add them here. The rules below come from that channel, where the person
approved them over three finished videos, and apply here too.

## The workflow (always in this order)

1. **Ideas.** When asked, propose 5 topics and recommend one. Each topic needs a hook, a breakdown, a twist and a one-line payoff.
2. **Script.** Write it in the structure below, with short lines and no target length. The person decides length.
   **The video is always exactly as long as the voiceover they send** (plus about 1 s of hold): a 2-minute voiceover makes a 2-minute video.
3. **Voiceover.** The person makes it in **ElevenLabs** and sends the MP3. Do **not** try to clone,
   pitch-shift or re-synthesize voices locally. It was tried (Chatterbox, Matchering, pitch shifting)
   and the person rejected every result as robotic or unclear. Use the MP3 exactly as delivered.
4. **Word timings.** Transcribe the MP3 with `faster-whisper` (`small.en`, `word_timestamps=True`) and save `words.json`
   plus `words.js` (`window.WORDS = [...]`, each item `{w, s, e}`).
5. **Storyboard first.** Render **6 key stills** (the person asks for "5 or 6 pictures") on one labelled sheet
   (3×2, timecode + spoken line under each frame). Send it, then **wait for approval or fixes before
   rendering the full video.** Check many more stills yourself first (20–30), to catch layout problems.
6. **Render** the full MP4 only after approval (with sound effects). Send it, add a row to the video log, commit and push the project.

## Script rules: "can't stop watching"

The person wants scripts that make people watch to the end, save, share, comment and follow.

1. **Hook in 1–2 s:** a contradiction or a shocking contrast, never an intro or a plain fact.
   A spec is "info, not a hook" ("This car has 1,000 hp" ✗). A contradiction is a hook
   ("This car has 1,000 hp. It's slower than a family hatchback off the line." ✓, if true).
2. **Story, not list.** The person rejected listicles ("3 cars… the third one will shock you") as boring
   and overused. Think like a top-tier creator: a story with stakes and characters, where every line raises
   a question the next line answers. Beats: **hook → curiosity (remove easy explanations) → question
   (say what the viewer wonders) → re-hook ("It's not X. Not Y. It's one thing.") → reveal → proof (simple
   numbers) → unexpected twist that connects back → quotable payoff → ending.**
3. **A new reveal every 3–5 s.** Cut any line that adds nothing new. Spec talk only when the number *is* the story.
4. **Short lines:** about 10 words or fewer, one idea each.
5. **Specific numbers**, never vague ("0–100 in 2.8 s", not "really fast").
6. **Talk to "you".**
7. **The "but" turn** about 70% of the way in, when attention drops.
8. **A quotable payoff line** that people repeat and share.
9. **Standalone ending, with no part 2 promised.** The person doesn't want to be committed to follow-up videos.
   No follow-begging or pity lines; if there is a follow call, keep it short and identity-based.
10. **Leave the viewer with something:** a fact they'll repeat to a friend, or something they can use
    (how to spot a bad deal, why their own car does X).
11. **Honest:** no invented statistics or made-up records. Check every real figure (prices, horsepower, times,
    sales numbers, dates) before the script is final, and tell the person the sources. Frame examples as examples.

## House style (carried over from the approved channel; change it only if the person asks)

- **Format:** 1080×1350 (4:5), 60 fps, 20 Mbps (see Render settings). Length = the voiceover's length plus about 1 s of hold.
- **Background:** warm cream paper, radial gradient `#EEE9E2` (centre) → `#CFC6BA` (edges), soft vignette,
  very light animated grain. No clutter.
- **Colours:** ink `#221d19`, soft ink `#3a332d`, muted labels `#7a7068`, **one accent: orange `#D9772B`**,
  used for key numbers (price, hp, speed, time) only.
- **Top line:** Inter Medium 46px, building **word by word in sync with the voice**. Each word blurs in
  (blur 12→0, y+10→0, about 0.3 s, ease-out). The full line is laid out centred from the start.
- **Big word:** Playfair Display *Italic* 500, 178px (auto-shrink to fit 950px). The key word or number of the
  line, **not** repeated in the top line. Black for words, orange for numbers. Blur 22→0 plus scale 1.06→1 in;
  blur out when replaced.
- **Bottom counter:** spaced-caps label (17px, letter-spacing .32em, muted) plus a big Inter ExtraBold number
  that **rolls** to its value with slight motion blur.
- **Hero object:** a clean, minimal, softly shaded drawing (a car, an engine, a part) with a soft shadow.
  No photos, no real footage.
- **Labels on parts:** thin black leader line + dot + spaced-caps label ending in a period ("TURBO.").
- **Icons:** thin line icons in white circles with a soft shadow, spaced-caps caption underneath.
- **Pacing:** a new visual beat every 1–2 seconds, always landing on the spoken word.
- **No static start, no fade-in from empty:** the video must grab attention from frame 1, or people skip.
  The hero is **already fully on screen at t=0** and **already moving** (wheels turning, slow push-in, a
  car rolling). Only the **text** has an entrance transition, starting with the first spoken word.
  Something visibly changes in the first second. Check the stills at t=0 and t=0.5 before sending the storyboard.
- **Clean text, always:** text (labels, captions, badges, counters, big words) must **never touch or overlap**
  objects, lines or other text. Keep clear space around every piece of text. If an object has to pass where a
  label is, fade the label out for that moment. Check this in the stills before sending the storyboard.
- **Brands:** never draw a manufacturer's real logo, badge or grille emblem, or copy real documents or real
  race footage. Draw generic cars that suggest the shape (a low wedge supercar, a boxy SUV) without
  copying a trademarked design detail. Saying the car's name in the script is fine.

## Motion and storytelling

1. **Show what the voice says.** Every line gets a visible **action**, not just text over an object
   ("floors it" → the car launches, speed lines, the counter rolls; "the turbo spools" → a cutaway turbo spins up).
2. **Mini-scenes:** move through 3–7 simple places (showroom, road, track, factory, garage, gas station…),
   joined by smooth camera moves (pan, push-in, zoom through an object), never hard cuts.
3. **Simple characters:** minimal, faceless figures (head, body, arms) in the palette that walk, drive, point and react.
4. **Objects that act:** doors open, wheels spin, needles sweep, gauges fill, keys turn, lights flick on, price tags flip.
5. **Sound effects:** subtle sounds on actions (whoosh on transitions, pop on number reveals, click for a key or
   door, a soft engine rumble or rev on launches), mixed well under the voice (SFX about −20 to −26 dB below it).
   Make them with `tools/make_sfx.py` (synthesised, no licences needed) or use CC0 sources and note the licences
   in the video folder. No music unless asked.
6. **Continuous camera, nothing pops (the person asked for this after the Porsche video).** Lay the scenes out on one
   big world and move one camera through it: a continuous glide right, down, right, up… between neighbouring scenes
   (see `volvo-seatbelt/`: `CELL`, `TRT`, `camAt`), with a slow drift during every hold so it never stops. Never let an
   object sit still and then vanish (in the Porsche video a car stayed parked behind the turntable and then just
   disappeared): everything leaves by moving (driving off, flying out, the camera gliding away) or by turning into the
   next thing. Keep each scene's drawing inside its own cell (clip it), so nothing from a neighbour shows up half-hidden.
7. **Retention devices the person approved:** end on the payoff line and land the last frame on the first frame so the
   Short loops; hide the hero thing (e.g. the seatbelt) until its reveal; trim long pauses in the voiceover
   (silence only, never pitch or speed changes: `volvo-seatbelt/audio/edit_voice.py`), and move a line that sounds
   like a second ending to the middle.
8. **New devices every video.** Don't reuse a template with the words swapped. Check the log below and avoid
   repeating the last video's tricks.

### The new bar: "Volvo Gave It Away" (`volvo-seatbelt/`)

The person called it "the best video you have done so far, I love everything, keep it up this way". Start every new
video from `volvo-seatbelt/index.html` (world camera, cell clipping, loop ending, text and counter system) and keep
its level: a story script with checked sources, the hero hidden until the reveal, an action on every line, period-
correct cars as the story moves through time, a continuous camera that never stops, nothing popping in or out, and an
ending that loops into the first frame. Change the devices and drawings every video; keep the quality.

### Motion density: the level the person approved ("way more graphic motion", "you cooked")

"Why MacBooks Cost So Much" (finance channel, copied here as `example-motion-video/`) set the bar. The person
compared it with the earlier videos and wanted this much motion from now on:

1. **An action on almost every line**, landing on the spoken word: a tag flips on "paying", parts explode on
   "apart", flaps flip on "$100", a cursor clicks on "click", a character walks in, a thought bubble pops on "want".
2. **Nothing ever sits still.** Constant micro-motion under every beat: objects float/bob, lights flicker,
   pulses run along wires, particles fly (metal flakes, sparks, dust), tags swing, the camera slowly pushes in.
3. **5–7 mini-scenes in about 60 s, none longer than about 10 s.**
4. **Vary the camera moves** and don't use the same one twice in a row: zoom through an object into the next
   scene, whip pan with motion blur, pan up/down, push into a screen/gauge/window, pull back to reveal.
   (The TikTok example only used sideways pans; that is the minimum, not the goal.)
5. **Things react to the voice:** counters roll on the number word, split-flap digits flip, totals tick up,
   needles sweep on "fast".
6. **Objects turn into the next idea** instead of just fading: coins fly to where the parts will land, tags fly
   into a screen, a block is carved into the case, a coin is sliced into a pie.
7. **Simple characters and props** for the human beats (a faceless figure walking in, reaching, a thought bubble).

Car-ready devices in the same spirit (use when they fit, invent new ones too): a car drives in already moving at
t=0 with wheels spinning; door/bonnet opens and the engine slides out; exploded engine flat-lay with labels;
cutaway turbo spinning up; tachometer needle sweeping to the redline; gear lever clicking through gears; speed
lines + road dashes rushing past; a dyno graph drawing hp/torque; a lap timer split-flapping; a fuel pump with
litres and price rolling; a depreciation price tag dropping year by year; a factory line assembling the car;
crash-test slow motion; a showroom configurator with cursor clicks (options adding to the price).

## Video log (devices used, so they aren't repeated by default)

| Video | Folder | Hero object | Devices used |
|---|---|---|---|
| Volvo Gave It Away (three-point seatbelt, 101 s, loops) | `volvo-seatbelt/` | Gift box tied with belt webbing; generic 1950s humpback, 1960s sedan, modern wagon and crashed sedan; front-view seated figure with V-shaped belt | **One continuous world camera** through 14 cells (right/down/right/up glides + drift in every hold), pulled back at the end into a map joined by a belt strap, then dived back into the first frame (loop); planet with orbiting cars + dashed lines + gift copies flying to each car; "$0" tag; crossed-out icons; "?" pin + glow ring hiding the belt; spinning TODAY clock; rivals receive gifts; year counter 2026→1958; factory with typed ID badge; thought bubble with a jet; jets with canopy pop, ejection seat, parachutes, one seat parachuting down into a 1950s car; x-ray driver + lap belt labels; crash into a wall (debris, dust, driver pitches forward, burst on the stomach); buckle sliding to the hip, straps drawing, numbered anchors 1-2-3, dashed V trace, click ring; side-view tip with FIXED stamp; conveyor line with belt badges; Sweden map dots flying into a −75% bar chart; patent stamp, rising factories, copies flying out, $0 seal; open door with a swinging unused belt, shrugging figure, dashed ring; tearing calendar to 1970, turning globe + pin on Victoria, gavel, four seats clicking; 420 dots flowing into car outlines; door opening and a person walking away from a crashed car to a dashed 1958 ghost. |

Add a row after every finished video.

## Technical setup

- Each video is a folder (e.g. `my-car-video/`) with `index.html` (the whole animation is one deterministic
  `seek(t)` function driven by `words.js`, exposing `window.seek`, `window.DUR` and `window.ready`),
  `words.js`/`words.json`, `assets/voice.mp3`, `assets/fonts/` (copy from the repo's `assets/fonts/`:
  Playfair Display Italic woff2; Inter is installed system-wide) and, once made, `assets/mix.wav` (voice + SFX).
- **`example-motion-video/` is the main reference** ("Why MacBooks Cost So Much"): start from this one. It has
  each scene as its own full-frame layer (`.scene`) and a transition list `TR` (`zoom` through a point, `panL`,
  `panU`, `zoomOut`) that moves the outgoing and incoming layers with blur; a push into a screen and pull back
  inside the last scene; a laptop/chip builder, a split-flap board, a pie slicer, a configurator with a cursor.
  Its `sfx/make_sfx.py` has extra generators (drill, riser, hum, scribble). Audio isn't included.
  **Gotcha:** hide inactive scene layers with `display: none`, never `visibility: hidden`: a child with
  `visibility: visible` (set by `set()`) shows through a hidden parent.
- **`example-video/` is the older reference** ("How TikTok Paid Me" from the finance channel): copy its structure
  and helpers (easing `E`, `prog`, `set`, the `TOPS`/`BIGS` text system, the camera that slides between scenes),
  not its visuals. Its audio isn't included.
- Render from inside the video folder:
  `node ../tools/render.cjs stills <dir> t1 t2 …` for stills, and
  `node ../tools/render.cjs video out/<name>_4x5_1080p60.mp4 60` for the MP4 (Playwright screenshots piped into
  FFmpeg; uses `assets/mix.wav` if present, otherwise `assets/voice.mp3`). About 13–20 frames
  per second, so a 75 s video takes about 6 minutes.
- **Audio:** make SFX with `sfx/make_sfx.py`, then run `bash ../tools/mix.sh` from the video folder: voice to
  −14 LUFS, SFX about 22 dB under it (`SFX_DB=-20 … -26` to change), fixed `volume=` gains plus a limiter.
  **Never use FFmpeg `loudnorm`**: in the finance channel it silently dropped the last ~3 s of the voice and the
  person heard nothing at the end. The render adds no loudness filter (`-af apad` only).
- **After every render, check the ending:** transcribe the last 5 s of the MP4 with faster-whisper and confirm the
  final spoken line is there before sending the video.
- 20 Mbps renders are about 150 MB per minute, over GitHub's 100 MB file limit. `out/` and `*.mp4` are in
  `.gitignore`: send the MP4 to the person directly and commit only the project files.
- Python tools (faster-whisper, numpy, soundfile, PIL) go in a venv in the scratchpad; PyTorch's own download
  host is blocked, so install from PyPI.
- The HyperFrames plugin CLI failed in this environment ("Invalid HyperFrames plugin release"), so the plain
  Playwright + FFmpeg pipeline is used instead.

## Render settings (the person's choice)

**1080×1350 (4:5), 60 fps, 20 Mbps** (H.264 `-b:v 20M -maxrate 24M -bufsize 40M`), AAC 256k, −14 LUFS (set in `tools/mix.sh`).

### 4:5 layout (positions on the 1080×1350 stage)
- Top line at top 92px; big word box at top 148px, height 220px, font 178px (auto-fit to 950px).
- Bottom counter at top 1142px, number 84px.
- The hero/scene area is the band between about y 400 and y 1120.
