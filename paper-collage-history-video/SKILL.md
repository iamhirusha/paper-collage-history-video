---
name: paper-collage-history-video
description: Use when making a vertical paper-collage history reel, or when someone asks for topic ideas, a script, or a video in this handcrafted cut-paper style.
---

# Paper-collage history video

Make one standalone vertical reel that looks handcrafted: separate paper pieces that slide, drop, pop, and assemble, timed to a calm narrated story. This is not a slideshow of finished pictures, and not a Ken Burns zoom over stills.

**Generate the beauty, code the motion.** Every scene is a generated, detailed paper-collage background plate, and every moving element is a generated, detailed cut-out animated over that plate. Code animates, adds shadows, labels, captions, and simple effects. Code never draws the scenery or the subjects.

Any agent can follow this file. The helper scripts sit in `scripts/`.

## Start of every job

1. If the person has not named a topic, ask one question: **What topic do you want the video about?** Do not start generating until they answer, unless they already asked for suggestions.
2. If they ask for suggestions, give 8 to 12 ideas before making anything. Cover the kinds of topics this style suits: a turning point in history, a famous event, how something was built or moved, a vehicle, a meal, a city. Each idea is one line: the topic, the question the video answers, and a good hook, the first sentence that drops the viewer into the situation. Then ask which one to make.
3. If they name a topic, confirm it in one line and continue. Do not split the story into episodes or "part 2".
4. Do not copy another channel's name, logo, or top bar.

Suggestion examples, only if they ask:

- Why the Liberty Bell cracked.
- The night of Paul Revere's ride.
- How the Erie Canal was dug by hand.
- How the Model T moving line cut the price of a car.
- Why early cars were steered with a tiller.
- Where the hamburger came from.
- Why ketchup was once sold as medicine.
- How ice was harvested and kept before refrigerators.
- How the printing press made books ordinary.
- The Great Fire of London and the brick city that replaced it.

## Script

Write the script before any picture.

- Length: about 60 to 90 seconds spoken, roughly 140 to 210 words. One complete story.
- Open inside the situation in the first sentence. No channel intro, no "in this video", no modern statistics in the hook.
- Then tell the cause, the event, and what changed afterward.
- Every fact must be real. If a date, number, or name is uncertain, check it before writing it in.
- One spoken line should cause one visible change: a piece arrives, a label pops, a route draws, an object opens or breaks.
- End on the consequence, not a call to action.
- Save as `script.txt`, one spoken sentence or short paragraph per line.

Show the script if the person asked to review it. If they said to just make the video, continue.

## Voice

- Voice: Kokoro `am_michael`, speed `0.95`, clear pace. Do not speed it up.
- `python scripts/voice.py script.txt voice.wav voice_timing.json`
- `voice.py` writes the start and end of each line and converts numbers for speech, including years, dates, times, prices, and fractions. Four-digit numbers from 1000 to 2099 are usually read as years; use a comma, as in `1,342`, to read one as a quantity.
- `python scripts/make_captions.py voice_timing.json captions.json`
  - Splits each line into short phrases, usually 3 to 7 words, and marks one gold keyword with asterisks. Review the result and change the keywords if needed.
  - Also check how each phrase will wrap on screen. A phrase that is a little too wide for one line should stay one line at a slightly smaller size, and a phrase on two lines must not leave one word alone on a line. `draw_caption` handles this, but rewrite a phrase that still wraps badly.
  - Timing within each line is estimated from the number of letters in the spoken form of each phrase, so a year such as 1773, read as "seventeen seventy-three", gets the time it takes to say. The caption still shows the written text. A line shorter than 3 words stays as one caption.
- Keep the phrase timings. Every entrance is placed on the words it illustrates.
- Burn captions. Do not leave the video without them.

## Picture rules

Canvas: **1080×1920, 9:16, 30 fps**. The scene fills the frame edge to edge.

- **No top bar.** No title strip, no channel name, no category label.
- **No frame.** No border, no colored margin, no strip of empty background along the top, bottom, left, or right. Ground, water, map, or sky must reach the edges. If a paper layer has a transparent edge, extend that layer so the gap is covered.
- Paper-collage look: a vintage illustrated book or scrapbook, not a flat cartoon. Figures and props look like printed illustrations cut from an old book and stuck on as stickers: a cream paper rim about 12 to 14 px wide with a slightly uneven hand-cut edge, and a soft warm-brown shadow down and to the right.
- Backgrounds are generated, detailed, full-bleed paper-collage plates of the place: a harbor, a winter lake, the open sea, a waterfront, the inside of a ship, a hill-country railway. Each story beat gets its own plate, with visible paper grain, torn cream paper edges, and soft shadows between the paper layers. Each plate has three depth layers: detailed foreground plants, a detailed midground, and a detailed background landscape, with individual trees, stonework, rooftops, terraces, and fields where the place has them. Do not use a flat solid color field, a plain paper wash as the main background, flat triangle mountains, simple geometric clouds, clip-art shapes, or large empty flat areas. Use aged book paper (`book_paper` in `scripts/aged.py`) only where the story calls for a page, such as under a document.
- Code does not draw scenery or subjects. Do not build mountains, trees, houses, buildings, animals, people, vehicles, or landscapes with `scripts/paperart.py` or any other drawing code. Code may only animate, and draw shadows, labels, captions, map texture, and simple effects such as steam, birds, leaves, and route dots.
- The 12 to 14 px rim is the width on screen, after the sticker is scaled for the scene. `--border` is measured in pixels of the input image, so choose it from the scale the sticker will be drawn at: `--border` = wanted on-screen rim / (sticker width on screen / input image width). For example, if a 600 px wide input is drawn 300 px wide on screen, the scale is 0.5, so use `--border 26` for a rim of about 13 px. If the sticker is drawn larger than its input, use a smaller `--border`. Check the result on screen, not in the saved PNG.
- A map scene uses a map traced from real geography, not a stylised blob. See "Map scene" below.
- Palette is colorful, warm, and saturated, in the Lost Ceylon Diaries paper-collage style: golden ochre, terracotta, deep red, rich green, turquoise water, warm cream paper, and the real colors of the place. Sad gray, dull brown-gray, sepia wash, washed-out, and muted colors are always a failure. Do not desaturate a scene to make it look vintage. Keep paper grain and cream cut edges, but keep the colors rich. Avoid only plastic-looking ice or water.
- Scrapbook details are welcome when they belong to the story: torn paper edges, a newspaper clipping, a small label, a stamp. Keep them as paper pieces, not decoration piled on for its own sake.
- Reject a piece if it looks like a simple cartoon, a vector icon, or a children's sticker sheet, or if it could be mistaken for something else, such as a bullock that reads as a sheep. Regenerate it as a detailed vintage illustration, naming its distinguishing features, until it reads instantly at phone size. Do not ship an ambiguous or crude piece and report it as a weaker scene. Fix it.
- When a scene shows several of the same kind of thing, such as three buildings, three houses, or two ships, make each one a different drawing. Do not paste copies of one sticker side by side.
- Every piece sits where it belongs: a crate on the ground or a dock, a ship on the water, a person standing on the ground. Nothing floats in the sky or on the sea unless the story says so.
- The picture matches the words. If the narration mentions a machine, a place, or a person at that moment, show it.
- Build each scene from layers, back to front: the full-bleed generated plate (which already holds the rear scenery and the foreground), then the main subject, secondary figures and props, foreground pieces if the story needs them, labels.
- Pieces keep the same drawing while they move. Do not regenerate a piece mid-move.
- Reuse the hero object across scenes when the story has one, such as a tea chest, a ship, or a tool.

Allowed moves, smooth and eased, with a slight overshoot and settle:

- slide in from a side
- drop in from above or rise from below
- pop scale from small to full
- stagger arrivals so pieces land one after another
- map: pin drops, label pops, dotted route draws on, a ship or marker follows the route
- transition: the hero object, enlarged, sweeps across the frame from off the left edge to off the right edge in about 0.32 seconds. It covers the cut at the middle, and the next scene is already underneath for the second half. See `scripts/transitions.py`.
- transition, optional: the next plate slides in as a paper layer over 0.6 seconds, with the old scene kept underneath so no black edge shows. See `scripts/plates.py`.
- small idle bob or drift while a piece holds

Not allowed as the main motion: whole-frame zoom, crossfade between finished posters, or a still held for more than about 3 seconds with nothing moving.

## Making the pieces

### Background plates

Generate **one plate per story beat**, vertical 9:16. Name each plate after its beat, such as `plates/plate_harbor.png`, and keep them in `plates/`.

Plate prompt, fill only the bracket:

> Vertical 9:16 full-bleed handcrafted layered paper collage scene of [SCENE WITH NAMED DETAIL], illustrated cut-paper style, visible paper grain and torn cream paper edges on every layer, soft shadows between paper layers, flat illustrated colour with rich detail in every layer, individual trees, stonework, rooftops, terraces, fields, three depth layers: detailed foreground plants, detailed midground, detailed background landscape, warm natural colours, the scene fills the frame edge to edge, no text, no letters, no border, no frame, no margin, no watermark.

Name the beauty in the bracket, or you will not get it. "Mountains and a train track" gives a flat, empty scene. "A stone railway viaduct with arches crossing a green valley in the Sri Lanka hill country, a tunnel mouth in a forested hillside, tea terraces in neat rows, layered forest" gives a rich one. For every plate, name:

1. The main structure with its material and parts: "stone viaduct with arches", "station building with tiled roof and platform", "wooden wharf with stacked crates".
2. The landscape in layers: foreground plants, midground fields, terraces, or street, background hills, buildings, or sea, and the sky.
3. The surface detail: terrace rows, stonework, roof tiles, individual trees, river, path, fences.
4. The open space where the hero piece will travel: the track, road, river, or clearing, left empty. Do not bake the hero train, person, animal, or ship into the plate if it needs to move. Generate it separately as a cut-out. The final plate may show the hero already in the scene.
5. The place and period, such as "1860s Ceylon" or "1840s Boston harbor", so buildings, clothes, and plants are right.

Plate rules:

- Full bleed, edge to edge. Reject any plate with a border, frame, margin, baked-in text or letters, watermark, flat triangle mountains, or large empty flat-colour areas. Regenerate it. Do not fix it in code.
- Keep warm natural colours consistent across all plates in one video: the same greens, the same cream paper, the same sky treatment, so the scenes feel like one world.

Prepare each plate oversized, so it can drift:

`python scripts/plates.py fit raw/plate_harbor.png plates/plate_harbor.png`

This scales and crops the plate to 1160×2048 and keeps its warm saturated color. Do not mute or desaturate it. (`python scripts/aged.py fit` still makes a still 1080×1920 plate, but the oversized plate is preferred.)

### Cut-outs

Prefer an image model that can return a transparent PNG, such as Google Flow or Gemini with an image model that supports transparency. Generate the hero object, each person, animal, vehicle, ship, building, and prop **alone**, as a paper cut-out sticker, with no text in the image.

Prompt shape:

> A handcrafted paper cut-out sticker of [SUBJECT WITH DISTINGUISHING FEATURES, side view], vintage printed book illustration, illustrated collage, visible paper texture, paper grain, rich warm saturated colors of the real subject, cream paper border, isolated on a plain flat background, no text, no frame.

Name the distinguishing features: "humped zebu bullock pulling a wooden cart loaded with coffee sacks", "1860s steam locomotive with tall chimney and cowcatcher", "railway workers carrying a wooden sleeper". Generic names give ambiguous animals and people. Use a side view for anything that travels.

If the model cannot do transparency, generate the piece on a plain flat background and cut it out:

`python scripts/cutout.py raw.png cut.png`

A background remover also works for pieces on a busy or shaded background.

Every sticker needs the cream rim. `cutout.py` adds one. If a transparent piece has no rim, or a thin or broken one, add it:

`python scripts/stickers.py cut/person.png stickers/person.png`

Pass a folder to do every PNG in it. Both `cutout.py` and `stickers.py` add transparent padding before the rim, so a piece that touches the edge of its image still gets a rim on every side. Then check each sticker on a checkerboard, and on a teal or dark background if you like. Reject leftover background, halos, rectangular cards, and missing rims. A crowd must be separate people or a cut-out group with a paper rim, not a photo rectangle.

The subject must read instantly at phone size. If a generated piece comes out wrong, crude, or ambiguous, regenerate it with a more specific prompt. Do not draw it in code, and do not ship it as a weaker scene.

Give every piece a soft shadow so it sits on the paper world instead of looking pasted flat: `paste_sprite(..., shadow=True, shadow_off=(9, 13), shadow_blur=9, shadow_alpha=0.32)`.

Reuse the same hero cut-out across all scenes, and mirror it with `flip=True` so it faces the direction of travel. Pieces keep the same drawing while they move.

Add all words later as labels or captions.

Labels are small paper cards: cream textured fill, bold brown serif text, thin brown border, slightly tilted by a few degrees. Use `paper_label` in `scripts/labels.py`, and pop them in on the words they name. Map pins come from `pin` in the same file.

A newspaper clipping is a good scrapbook beat when the story has a real newspaper moment. Make one with:

`python scripts/newspaper.py paper/newspaper.png "MASTHEAD" "Month Year" "First line|Second line"`

Drop it in tilted, and only print wording that is real.

## Map scene

- Trace the real outline of the land from longitude and latitude points, in order around the coast, and project those points onto the canvas. Do not use a narrow stylised blob.
- Put a cream rim polygon, slightly larger, under the land polygon. Give the land layered paper greens and about 2,600 texture speckles clipped to the land, add contour rings for hills, and use a paper ocean with wave arcs. Keep the approved aged-map colours: a deep teal paper ocean and tan or rich green paper land, full bleed.
- Labelled pins pop at the places in the story, a dotted route draws between them (dark red dots with a cream outline), and a tiny hero piece follows the route.
- Check the shape against the real geography. A recognisable shape with labels beats a pretty blob.

## Animation

Use `scripts/engine.py` for easing, paste, shadow, slide, drop, pop, and idle motion, and `scripts/plates.py` for the plate.

- Plate drift: the plate moves slowly behind the pieces, a parallax drift. `paste_plate(canvas, plate, t, seg_start)` places the oversized plate at `x = -40 + 18*sin((t-seg_start)*0.35)`, `y = -64 + 12*cos((t-seg_start)*0.28)`. The plate is larger than the frame, so it always covers every edge. Do not paste a 1080×1920 background at an offset, because that leaves a black edge.
- Pieces slide, drop, or pop in staggered, timed to the exact spoken words, with an ease-out-back overshoot and settle.
- The hero piece travels through the open space left in the plate: along the track, road, or river, shrinking slightly with distance, and tilting a few degrees on a slope.
- Micro-motion everywhere, so nothing stays still for more than about 3 seconds: idle bob, drifting clouds that are part of the plate's motion, birds as simple arcs, soft steam puffs rising, growing, and fading, falling leaves, and sleepers, labels, or pins popping in sequence about 0.5 seconds apart.
- Code-drawn effects are fine only for shadows, steam, birds, dots, leaves, labels, captions, and map texture. Never for scenery or subjects.

Write a scene function per beat. Composite in painter's order. Typical timing inside a scene: the background is already there, then pieces arrive one after another about 0.3 to 0.8 seconds apart, each move lasting about 0.5 to 0.9 seconds, with labels popping on the words they name. Figures and ships keep a small idle bob.

Scene changes use the object wipe from `scripts/transitions.py`, the transition approved on the ice reel: `wipe_windows(scene_starts)`, `scene_under_wipe(...)` to pick the scene, and `x, y, rot, scale = wipe_pose(w, hero)` for the object, passing the same sprite you paste. `wipe_pose` scales the object so it covers the full width and height of the frame, whatever its shape, and starts and ends its path fully off screen, so it never pops in or out. The wipe lasts about 0.32 seconds and must not stop over the subject. Put a whoosh on each wipe.

A paper-layer slide is also allowed: the next plate slides in over the old scene over 0.6 seconds with ease-out-cubic, with a 16 px dark paper-edge shadow on its leading edge. `paper_slide(canvas, next_plate, t, cut_time, next_seg_start)` in `scripts/plates.py` does this. The old scene stays underneath until the new plate covers it, so no black edge appears, and the slide ends exactly on the drifting plate position. Use it for some cuts or all of them, but it does not replace the wipe as the default. Do not use crossfades or whole-frame zooms.

After the scene and the wipe are drawn, apply the paper grade, then draw the caption:

`canvas = paper_grade(canvas)` from `scripts/aged.py`

The grade keeps the frame colorful, adds a light warm tint and fixed paper grain that does not flicker, and must not desaturate the picture. Captions go on after the grade so they stay clean white and gold. Do not paste a top bar.

Captions:

- Short phrases, usually 3 to 7 words, timed to the narration.
- Bold white serif, size 72, with one gold italic keyword, and a thick black outline (stroke 5) so the words stay clear on snow, water, and busy collage. Mark that keyword with `*asterisks*`. This is the approved caption style. Do not make the outline thinner or the text smaller.
- Centered horizontally, **vertical center at y=1460** of 1920. Do not place them near the bottom edge, where the app interface covers them.
- Use `draw_caption` from `scripts/captions.py`. Load the generated file with `load_captions("captions.json")` and find the caption for a frame with `caption_at(caps, t)`.
- Do not leave one word alone on a line. `draw_caption` keeps a slightly too-wide phrase on one line by shrinking it a little, and balances a two-line phrase. Look through the captions and fix any phrase that still leaves a single word on its own line.
- Source Serif Pro Regular, Bold, and Italic are bundled in `assets/fonts`, along with their license.

Render frames to `frames/%05d.jpg`. If you change the layout, render into a new folder. Do not reuse old frames.

## Sound

- No background music unless the person asks for it. Music was rejected as annoying.
- Voiceover at **100%**, its full recorded level.
- Sound design is sparse: a few short, quiet sounds per reel, each tied to a visible or mentioned thing (see "Sound design" below). No ambience beds, no generic pop/whoosh on every entrance. Silence otherwise.
- Each sound must match a specific visual action. If in doubt, leave it out. Annoying sound is worse than no sound.
- Create `sfx_timeline.json`, a list of events with time in seconds from the start of the voice. Available sounds in `assets/sfx` are `pop`, `splash`, `whoosh`, `woodhit`, `riser`, `deephit`, `paperslide`, `shutter`, `stamp`, `pintick`, and `pencil`:

  ```json
  [
    {"time": 0.4, "sound": "whoosh"},
    {"time": 2.1, "sound": "pop"},
    {"time": 3.5, "sound": "woodhit"},
    {"time": 4.2, "sound": "splash"}
  ]
  ```

- Build `sfx.wav` on the same timeline as the voice, with the same length:
  `python scripts/build_sfx.py voice.wav sfx_timeline.json sfx.wav`
  - Do not pass `voice_timing.json` or `captions.json` to place a whoosh at the start of every line or caption. That puts a generic sound on every entrance, which is the annoying pattern. Write a sparse `sfx_timeline.json` instead.
  - Without a timeline, `python scripts/build_sfx.py voice.wav sfx.wav` uses `voice_timing.json` beside the voice file, or else in the current directory. Use `[]` as the timeline for a silent effects track.
- Then mix:
  `python scripts/mix.py voice.wav sfx.wav mix.wav 0.70`
- `scripts/make_sfx.py` synthesizes all of them (`pop`, `splash`, `whoosh`, `woodhit`, `riser`, `deephit`, `paperslide`, `shutter`, `stamp`, `pintick`, and `pencil`) if no sound library is available.

## Quality gate, before the full render

This is what stops poor graphics from shipping.

1. Before rendering the full video, render one frame from **every** scene at full 1080×1920, about 62% through each segment, and build a contact sheet.
2. Look at every frame full size, not only the contact sheet. Reject and regenerate any scene with flat code-drawn shapes, triangle mountains, empty areas, an ambiguous animal or person, a blob map, a border or frame, baked-in text, a hero piece with no shadow, or captions covered or at the bottom.
3. Render the full frame sequence only after every scene passes.

## Export and check

`python scripts/assemble.py frames/%05d.jpg mix.wav output.mp4`

Check before delivering:

- File is 1080×1920, display aspect 9:16, 30 fps.
- First frame and a frame from every scene: no top bar, no border, picture reaches all four edges.
- Captions sit around y=1460, not down at the bottom.
- Motion is separate pieces, not a slideshow.
- The art looks like detailed layered paper-collage plates with cream-rimmed printed cut-outs, not flat cartoon pieces or code-drawn shapes on a solid color.
- Every scene is a generated plate with three depth layers, and every moving element is a generated cut-out with a soft shadow.
- The plate drifts, pieces arrive staggered on the spoken words, and nothing stays still for more than about 3 seconds.
- Frames from the transitions show no black edge.
- Repeated buildings or objects are different drawings, and every prop sits where it belongs.
- Each transition is a quick sweep, about a third of a second, and the wipe object does not stay over the subject, or a 0.6 second paper-layer slide.
- No caption leaves one word alone on a line.
- Each scene shows what the narration says at that moment.
- Voice is easy to hear. Animation sounds are quieter than the voice, about 70%. Sparse AE and diegetic sounds only, no ambience beds. No music unless requested.
- Watch or sample the whole length, including transitions.

## Caption, description, and thumbnail

Every finished video also gets three publishing files. Make them after the picture and audio are checked.

1. **Post caption** (`caption.txt`). The short text that goes with the reel on Instagram, TikTok, Facebook, or YouTube Shorts.
   - Write one short line, a few words, clear and sweet. No hashtags unless asked.
   - Examples: Ice across the ocean. They threw the tea into the harbor.

2. **Description** (`description.txt`). A fuller summary for YouTube or a post that needs more context.
   - 120 to 220 words.
   - Tell the story in order: setup, cause, event, consequence.
   - Use only facts that are in the script or that you checked.
   - Plain sentences. No hashtags required.

3. **Thumbnail** (`thumbnail.jpg`), 1080×1920.
   - Use a strong frame from the video, with the burned-in narration caption removed. Render that moment again without captions if needed.
   - Show the hero subject clearly: the ship, the object, the place.
   - Add a title of 2 to 4 huge words, the topic name or the hook, split over two lines. The first line is bold white and the second line is gold italic, both in Source Serif Pro with a heavy black outline, the same lettering style as the captions. No card behind the title.
   - `python scripts/thumbnail.py frame_without_caption.jpg thumbnail.jpg "ICE ACROSS" "THE OCEAN"`
   - Put the title in the upper part of the frame, not over the main subject, and keep it inside the center so a profile grid crop does not cut the words.
   - No channel logo, no top bar, no border around the whole image.
   - Check the thumbnail at phone size. The words must be readable.

Deliver the MP4 together with the caption, the description, and the thumbnail. Say what topic it covers. Fix any weak or ambiguous scene before delivering instead of shipping it. If something truly could not be fixed, say so plainly.

## Do not

- Do not add a branded header.
- Do not letterbox or leave a margin.
- Do not put captions at the bottom.
- Do not add music by default.
- Do not add ambience beds, or generic motion sounds on every entrance.
- Do not make a multi-part series.
- Do not present a sequence of still images as this style.
- Do not draw scenery or subjects in code.
- Do not ship an ambiguous or crude piece as a weaker scene.

## Pacing and hooks — do not bore the viewer (user criticism 2027-01-01)

The user said the tourism and cinnamon reels stay 10-20 seconds in the same scene, boring, he lost interest watching, "we need hooks". He is right. Beautiful plates do not save slow pacing.

- HOOK in first 2 seconds: first spoken line is a surprising claim/question, first frame already shows the hero subject + a big label/question card. No slow establishing scene.
- Visual change every 2-4 seconds MAXIMUM. A scene/plate may not hold longer than ~5 seconds, and even then something new must enter, pop, move across, or change every 2-3 seconds inside it. Never 10-20 seconds on one plate with only parallax drift.
- Cut on phrases, not sentences: split narration into short phrases (3-7 words, caption chunks) and put a cut, pop, label, route draw, camera punch-in or new element on almost every phrase.
- More plates, shorter beats: plan 18-25 visual beats for 60-90s, not 8-10 scenes. Reuse plates with different crops/elements/labels if needed rather than holding.
- Pattern interrupts every ~7-10 seconds: question label ("But why?"), number card, map pin drop, hero object scale-up transition, side-by-side comparison, before/after split.
- Keep sentences short in script: prefer 8-14 word lines. Long sentences force long scenes. Total still 140-210 words, but more, shorter lines = more cuts.
- Motion inside a plate must be obvious at phone size: hero travels across frame, elements stagger in, labels pop, steam/leaves/birds. Slow drift alone does not count as motion.
- Check pacing before rendering: list segment durations; reject any segment >5s without a new visual event, and any 10s stretch without a pattern interrupt. Report longest scene duration when delivering.

## Attention elements: signs, people, real things (user instruction 2027-01-01)

The user wants constant recognisable elements popping in to hold attention, not just scenery. Whenever the narration mentions something concrete, SHOW that thing as its own paper element:

- **Place / town / village mentioned** → add a sign element with that place name, in the authentic style of that country and period, popping in on the spoken name. For a Sri Lankan railway station, use the white or cream trilingual board described below, not a yellow board. For any other country, research that place's real sign and match it. Do not put a Sri Lankan station board on a topic that is not Sri Lanka.
- **Person mentioned** → find that person (search for reference images of the historical figure) and make a paper cut-out element of them — portrait/figure in collage style based on how they actually looked, with a name label card. E.g. Marco Polo, Ibn Battuta, a king, an inventor. Never a generic person when a real named person is being talked about.
- **Object / number / date mentioned** → that object as a cut-out, or a big number/date paper card popping in.
- **Always be adding**: plan an attention element for almost every phrase — sign, person, object, label, map pin, number card. If a phrase has nothing new appearing, rewrite the visual plan.
- These elements follow the pacing rules: hook first 2s, visual change every 2-4s, pattern interrupt every 7-10s. Signs and people ARE the pattern interrupts.

## SHOW EVERYTHING YOU MENTION — no slideshow (user, angry, 2027-01-01)

"show everything you mention on the video. these shit still feels like a fucking slideshow"

Hard rule, overrides scenery-first thinking:
- Every concrete thing named in narration MUST appear on screen at that moment, as its own element, doing something: place → its station/road sign + the place; person → that person's cut-out + name label; object → that object cut-out; number/date → big number/date card; action → the element performs it (ship sails, train climbs, bark peels, quills roll, plane lands, tourists arrive, map route draws).
- Never talk over generic pretty scenery while mentioning things that are not visible. If the script mentions it and the frame doesn't show it, the frame is wrong — add the element or cut the line.
- No slideshow feel: elements must MOVE with purpose across/through the scene, assemble, transform, travel along routes, enter/exit, interact. A plate with a sticker bobbing on it is a slideshow. Camera punch-ins on the mentioned element, elements scaling up to transition, layers sliding at different speeds.
- Script-to-visual checklist before rendering: list every noun/place/person/number/action in script, map each to the element + timestamp that shows it. Any unmapped mention = fix before render. Report this checklist.
- Combined with pacing: hook 2s, visual change 2-4s, plate max ~5s, pattern interrupt 7-10s, attention element almost every phrase.
- Hook examples the user wants (2027-01-01): question hooks in first 2 seconds, spoken + big label card, e.g. cinnamon: "Why is Ceylon cinnamon considered the world's best cinnamon?"; tourism: "How did Sri Lanka become the next Bali?" Answer the hook question through the story; a comparison hook is a question, not a proven claim.
- ALWAYS grab the viewer's attention and keep it (user, 2027-01-01). This is the top rule, above beauty: hook question first 2s, then earn the next 3 seconds, every 3 seconds, for the whole reel — new element, sign, person, number, movement, question, payoff. If a stretch would let a scrolling viewer swipe away, it fails, however pretty it is.

## Authentic Sri Lanka references — signs, flag, map, vibes (user, with reference images 2027-01-01)

The station-sign and Pinterest reference images named in the pull request were not included in the repo. Use the written rules below, and search Google or Pinterest for real Sri Lanka signs, flags, maps, and places before inventing any.

- **Railway station name boards are WHITE/cream boards with BLACK text, trilingual**: Sinhala on top, Tamil in middle, ENGLISH CAPS at bottom (e.g. NANU-OYA, PATTIPOLA, HATTON, GALLE, ELLA, COLOMBO FORT, PERADENIYA JUNCTION), sometimes "FEET ABOVE MEAN SEA LEVEL" small at bottom, hanging from platform roof or on posts. NOT yellow boards. Our yellow Sinhala+English signs were wrong — fix to white trilingual style. If Tamil shaping is a problem, solve the font/shaping, do not silently drop a language or change colours.
- **Sri Lanka flag must be the REAL flag**: search for it, match maroon field, gold lion holding sword, four bo leaves in corners, green and orange vertical stripes, gold border. Never a stylised/invented lion or wrong colours.
- **Map must be the REAL Sri Lanka shape**: find a real Sri Lanka map/outline image, trace that exact teardrop shape with correct proportions (wider north, pointed south, Jaffna peninsula), check against reference side by side. A generic blob that "is not Sri Lanka" fails.
- **Sri Lankan vibe elements** (from user's Pinterest reference, use these recognisable things as elements): blue/teal train with people hanging at open doors, Nine Arch Bridge Ella, ELLA station sign, green tuk-tuk, coconut tree hill Mirissa, Galle lighthouse + palm trees at sunset, rope swing over beach with flag, Seema Malaka temple on water, Kandy lake wall, tea hills train curve, stilt/rope swing, red dress coconut hill. Search Pinterest/Google "Sri Lanka" for more real elements for any topic, make paper elements from what you find.
- General rule for ANY country/topic: search real references for flags, signs, maps, uniforms, buildings before drawing them. Authentic recognisable detail is an attention element; invented wrong detail kills trust with local viewers.

## Sound design: sparse sounds only (user 2027-01-01)

- No background music unless the person asks for it.
- A few short sounds per reel, each tied to a visible or mentioned thing. A bird mentioned or shown as the focus gets one short bird sound. Water in focus gets a brief water sound. A soda gets a pop and fizz. A train in focus gets a short whistle. Then it stops.
- Use the matching effect for the action: `whoosh` on a major transition or reveal, `riser` before a payoff, `deephit` on a big number, date, or flag, `paperslide` on a sign or label card, `shutter` on a person or photo reveal, `stamp` on a stamp, `pintick` when a map pin drops, `pencil` when a route draws.
- No ambience beds. No birdsong, chatter, or waves running under a scene. Silence under the voice is fine and preferred.
- Do not put a generic whoosh, pop, or wood hit on every entrance.
- Keep the voice at 100%. Animation sounds stay quieter than the voice, about 70%.
- If in doubt, leave the sound out. An annoying sound is worse than no sound.
- Keep the current narrator unless the person picks a new one.

- **Correct flag for every nation/era, always** (user 2027-01-01): when British are mentioned/shown use British flag, Dutch → Dutch/VOC flag, Portuguese → Portuguese flag, Arab traders → appropriate period banner/flag, Sri Lanka → real Sri Lanka flag. This applies to ships too: a Portuguese ship flies Portuguese colours, Dutch ship Dutch/VOC, British ship Union Jack/Red Ensign. Never reuse one ship cut-out with Dutch flags for Portuguese/Arab/British beats. Search real period flags, match them, paper-ify. Same for uniforms, buildings, signs of that nation.

## Lost Ceylon Diaries study (3 reels user sent 2027-01-01)

Studied: bird-in-wallet banknotes (DhkwSWjKcQV), flavours/Culture Colombo (DfL0o-7tLhD), Bulto sweet (Dd_Z06rtn1D). Music/SFX could not be verified from playback (speech only returned) — do not assume their SFX pattern; keep our sparse AE rule.

Copy:
- One warm documentary narrator, short sentences, real pauses, emphasis on names/numbers. Staccato short lines feel faster without rushing voice.
- Hook first 2s: question/promise/curiosity gap, never slow intro. Bulto strongest: "One coin could buy you something unforgettable." + DO YOU REMEMBER card + thought-bubble sweet.
- Do not copy the small persistent series header at the top. This format has no top bar, title strip, channel name, or category label.
- Show thing when said, tightly synced, exaggerate scale for memory objects (giant Bulto, huge coins, banknote then bird cut-out, map then dish).
- Hard cuts, new visual every 3-6s, 2-4s for punchy/nostalgia. Longer holds only per section in list reels.
- Keep one caption system: bold white serif, size 72, one gold italic keyword, thick black outline, centered near y=1460. Do not switch to bold white all-caps fragments low on the left, and do not mix systems in one reel.
- Structure hook -> sectioned journey -> reflective one-line thesis close. No spoken CTA/follow ask; ending line is takeaway. The post caption stays a few words, short, clear, and sweet, with no hashtags unless asked.
- Runtime: list reels can run 2:30, single subject ~1:40 shape safer; ours 60-90s still fine, do not pad.

## UNIVERSAL — any country, any topic (user 2027-01-02)

This skill is NOT Sri Lanka-only. The Sri Lanka rules above are one worked example. Whatever the user names — London/UK, American food, Australia, anywhere, any topic — build it the same way, in that place's own colours and signatures.

Before writing/generating, RESEARCH that place/topic:
- Search web + Pinterest + Google Images for the real signatures: landmarks, signs, flags, uniforms, vehicles, food, architecture, colours, typography. London = red telephone box, Big Ben, Tube roundel, black cab, red double-decker, Union Jack. American food = diner, burger/fries, Route 66 sign, Stars and Stripes. Australia = Sydney Opera House, red earth, eucalyptus, kangaroo, Southern Cross flag.
- Find real reference images first, then paper-ify them. Never invent a sign/flag/building from memory when it can be searched.
- Research the facts/history too, then script from real facts.

Colour everywhere: warm, saturated, attractive, and colorful, matching the place (London red/gold/cream, Australia ochre/turquoise, Sri Lanka green/terracotta/gold). Grey, dull, washed-out, muted, sepia, and sad gray colours are a failure in ANY country. Reject and regenerate with warm saturated golden light in the prompt. Matching colours means the palette fits the place, never that it goes grey for a grey place; even London is warm red, gold and cream paper.

Lost Ceylon Diaries color check (2027-01-02): their paper-collage frames are colorful, not gray. The ice reel uses golden ochre walls, terracotta roofs, deep red floors, rich green palms and walls, turquoise water, deep blue night sky, and a warm yellow sun. Copy that richness of color, with paper grain and cream sticker rims, for every country. Do not copy their top bar or logos. A brown-gray street, a sepia wash, or a desaturated grade fails this check.

Animation everywhere: elements come in from all sides — up, down, sideways — slow, smooth, eased, slight overshoot and settle, parallax layers at different speeds, stagger arrivals. No slideshow, no static poster holds, in any topic.

Everything else in this skill applies universally: hook first 2s, new visual every 2-4s, show everything mentioned, named people labelled, real signs/flags/maps for that nation and era including on ships/vehicles, detailed generated plates + cut-outs (generate beauty, code motion), no music unless asked, sparse cinematic sound only when focal, no ambience beds, one caption system, reflective close no spoken CTA, 1080p only + thumbnail full hook + caption + description, full-size frame check every scene.

## Delivery (user 2027-01-01)
- ONLY 1080p video from now. Do not make/send 720p versions.
- Always deliver with the video: thumbnail + Instagram caption + description.

## Colour correction (user 2027-01-02, tea reel)
Warm saturated does NOT mean oversaturated neon. Tea reel colours were too much and gave an Indian look. Palette: warm, natural, paper-like, like Sigiriya/cinnamon reels — rich but believable, golden light, no neon turquoise/pink/orange overload, no rainbow awnings. Country look must be that country specifically: Sri Lanka must not read as India (avoid Indian street/awning/colour clichés, research real Sri Lankan kade/bakery/home look). Grey is failure, neon is also failure. Aim middle: warm natural paper.
Animation correction same reel: still felt slideshow with some animations. Elements must continuously travel/assemble/transform, layers move at different speeds, hero elements move across frame, camera punch-ins, steam/pour/dunk actions performed, something moving every second. Pops on a static plate = slideshow = failure.

## STYLE LOCK (user 2027-01-02)
Previous reels (Sigiriya, cinnamon, tourism, Kandy remake) were so good — that exact style is locked. Do not change visual style, palette, captions or music approach without user explicitly asking. New topics/countries use same style with that place's real signatures, colours natural warm paper like previous reels.

## STYLE ANCHOR — Lost Ceylon Diaries (user 2027-01-02: "we are going away from that style")
Every reel must stay in Lost Ceylon Diaries style as studied: calm measured documentary narrator, short sentences with pauses, hook question/promise first 2s, no series header or top bar, show thing when said with exaggerated scale for memory objects, hard cuts new visual 3-6s (2-4 punchy), one caption system (ours serif + gold keyword), reflective one-line thesis close, no spoken CTA, natural warm paper colours, archival/cinematic feel, map/sign/flag reveals. Previous good reels (Sigiriya/cinnamon/tourism/Kandy) are our version of that style — match them. Neon, grey, slideshow, ambience beds, generic pops = drifting away = failure.

## Voices user picked (2027-01-02)
Funny, happy, natural podcast voices, Muse tts speed 108, Sinhala words phonetic in voice script only (kee-ree teh, kah-hah-tah, hah-koo-roo, teh eh-kahk boh-moo-dah), captions correct spelling:
- Funny male: avocado_v2:vd2_r8_rep5k_2641_v068_28k_g5k (Jubilant Tower, cheerful) — user: "this one is good"
- Wacky low playful female: avocado_v2:vd3_vd2_r8_rep1k_0757_v068_28k_g5k (Wacky Haystack, American low cheerful) — user: "2 is good"
Use these when user wants funny/happy delivery; calm documentary narrator remains for Lost Ceylon history style unless he asks funny. Real Sinhala gTTS voice rejected: not cheerful.
