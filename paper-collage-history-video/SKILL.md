---
name: paper-collage-history-video
description: Use when making a vertical paper-collage history reel, or when someone asks for topic ideas, a script, or a video in this handcrafted cut-paper style.
---

# Paper-collage history video

Make one standalone vertical reel that looks handcrafted: separate paper pieces that slide, drop, pop, and assemble, timed to a calm narrated story. This is not a slideshow of finished pictures, and not a Ken Burns zoom over stills.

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
- Backgrounds are full-bleed painted vintage illustrations of the place: a harbor, a winter lake, the open sea, a waterfront, the inside of a ship, with the sky, clouds, water, trees, and distant buildings painted into the plate in watercolor and ink on aged paper. Each scene gets its own painted place. Do not use a flat solid color field, a plain paper wash as the main background, simple geometric clouds, or clip-art shapes. Use aged book paper (`book_paper` in `scripts/aged.py`) only where the story calls for a page, such as under a document.
- The 12 to 14 px rim is the width on screen, after the sticker is scaled for the scene. `--border` is measured in pixels of the input image, so choose it from the scale the sticker will be drawn at: `--border` = wanted on-screen rim / (sticker width on screen / input image width). For example, if a 600 px wide input is drawn 300 px wide on screen, the scale is 0.5, so use `--border 26` for a rim of about 13 px. If the sticker is drawn larger than its input, use a smaller `--border`. Check the result on screen, not in the saved PNG.
- A map scene uses an aged map plate: a deep teal paper ocean and tan paper continents with a thin cream rim and a soft shadow, full bleed.
- Palette is muted and vintage: warm browns, faded reds, dusty blues, cream. Avoid bright poster colors and plastic-looking ice or water.
- Scrapbook details are welcome when they belong to the story: torn paper edges, a newspaper clipping, a small label, a stamp. Keep them as paper pieces, not decoration piled on for its own sake.
- Reject a piece if it looks like a simple cartoon, a vector icon, or a children's sticker sheet. Redraw it as a detailed vintage illustration before animating.
- When a scene shows several of the same kind of thing, such as three buildings, three houses, or two ships, make each one a different drawing. Do not paste copies of one sticker side by side.
- Every piece sits where it belongs: a crate on the ground or a dock, a ship on the water, a person standing on the ground. Nothing floats in the sky or on the sea unless the story says so.
- The picture matches the words. If the narration mentions a machine, a place, or a person at that moment, show it.
- Build each scene from layers, back to front: full-bleed paper background, rear scenery, main subject, secondary figures, foreground ground or water, labels.
- Pieces keep the same drawing while they move. Do not regenerate a piece mid-move.
- Reuse the hero object across scenes when the story has one, such as a tea chest, a ship, or a tool.

Allowed moves, smooth and eased, with a slight overshoot and settle:

- slide in from a side
- drop in from above or rise from below
- pop scale from small to full
- stagger arrivals so pieces land one after another
- map: pin drops, label pops, dotted route draws on, a ship or marker follows the route
- transition: the hero object, enlarged, sweeps across the frame from off the left edge to off the right edge in about 0.32 seconds. It covers the cut at the middle, and the next scene is already underneath for the second half. See `scripts/transitions.py`.
- small idle bob or drift while a piece holds

Not allowed as the main motion: whole-frame zoom, crossfade between finished posters, or a still held for more than about 3 seconds with nothing moving.

## Making the pieces

Backgrounds first. Generate each scene's background as a full painted vintage illustration, portrait, with no text, no border, and no frame. Prompt shape:

> Full bleed vintage book illustration of [place and year], painted aged paper, [sky and light], [water, land, distant buildings or trees], muted colors, soft watercolor and ink, paper grain, no text, no border, no frame.

Then fit it to the frame:

`python scripts/aged.py fit raw/bg_harbor.png paper/bg_harbor.png`

This scales and crops the plate to 1080×1920 so it reaches every edge, and mutes and warms it slightly so all scenes share one palette. Backgrounds that already contain the place look richer than empty skies with separate scenery pasted on.

Pieces:

Prefer an image model that can return a transparent PNG, such as Google Flow or Gemini with an image model that supports transparency. Generate each person, ship, building, and prop **alone**, as a paper cut-out sticker, with no text in the image.

Prompt shape:

> A single isolated vintage printed book illustration of [subject], hand colored engraving or watercolor print, muted sepia and dusty colors, aged paper texture, ink linework, plain flat pale background, no text, no border.

If the model cannot do transparency, generate the piece on a plain flat background and cut it out:

`python scripts/cutout.py raw.png cut.png`

A background remover also works for pieces on a busy or shaded background.

Every sticker needs the cream rim. `cutout.py` adds one. If a transparent piece has no rim, or a thin or broken one, add it:

`python scripts/stickers.py cut/person.png stickers/person.png`

Pass a folder to do every PNG in it. Then check each sticker on a teal or dark background. Reject leftover background, halos, rectangular cards, and missing rims. A crowd must be separate people or a cut-out group with a paper rim, not a photo rectangle.

If a generated prop or building comes out wrong, draw it instead as a vintage illustration with ink outlines, muted color, paper grain, and aging, then add the rim with `scripts/stickers.py`.

Add all words later as labels or captions.

Labels are small paper cards: cream textured fill, bold brown serif text, thin brown border, slightly tilted by a few degrees. Use `paper_label` in `scripts/labels.py`, and pop them in on the words they name. Map pins come from `pin` in the same file.

A newspaper clipping is a good scrapbook beat when the story has a real newspaper moment. Make one with:

`python scripts/newspaper.py paper/newspaper.png "MASTHEAD" "Month Year" "First line|Second line"`

Drop it in tilted, and only print wording that is real.

## Animation

Use `scripts/engine.py` for easing, paste, shadow, slide, drop, pop, and idle motion. Paste backgrounds with shadow off, at (0, 0), covering the whole frame. Keep every background full frame for the whole scene, including during transitions. Do not slide a background in from a side, because that leaves a black edge.

Write a scene function per beat. Composite in painter's order. Typical timing inside a scene: the background is already there, then pieces arrive one after another about 0.3 to 0.8 seconds apart, each move lasting about 0.5 to 0.9 seconds, with labels popping on the words they name. Figures and ships keep a small idle bob.

Scene changes use the object wipe from `scripts/transitions.py`: `wipe_windows(scene_starts)`, `scene_under_wipe(...)` to pick the scene, and `x, y, rot, scale = wipe_pose(w, hero)` for the object, passing the same sprite you paste. `wipe_pose` scales the object so it covers the full width and height of the frame, whatever its shape, and starts and ends its path fully off screen, so it never pops in or out. The wipe lasts about 0.32 seconds and must not stop over the subject. Put a whoosh on each wipe.

After the scene and the wipe are drawn, apply the paper grade, then draw the caption:

`canvas = paper_grade(canvas)` from `scripts/aged.py`

The grade slightly desaturates the frame, warms it, and adds a fixed paper grain that does not flicker. Captions go on after the grade so they stay clean white and gold. Do not paste a top bar.

Captions:

- Short phrases, usually 3 to 7 words, timed to the narration.
- Bold white serif, with one gold italic keyword, and a thick black outline so the words stay clear on snow, water, and busy collage. Mark that keyword with `*asterisks*`.
- Centered horizontally, **vertical center at y=1460** of 1920. Do not place them near the bottom edge, where the app interface covers them.
- Use `draw_caption` from `scripts/captions.py`. Load the generated file with `load_captions("captions.json")` and find the caption for a frame with `caption_at(caps, t)`.
- Do not leave one word alone on a line. `draw_caption` keeps a slightly too-wide phrase on one line by shrinking it a little, and balances a two-line phrase. Look through the captions and fix any phrase that still leaves a single word on its own line.
- Source Serif Pro Regular, Bold, and Italic are bundled in `assets/fonts`, along with their license.

Render frames to `frames/%05d.jpg`. If you change the layout, render into a new folder. Do not reuse old frames.

## Sound

- No background music unless the person asks for it. Music was rejected as annoying.
- Voiceover at **100%**, its full recorded level.
- Animation sounds at **70%** of the voice. These are the whooshes, pops, paper hits, and splashes on the moves.
- Put a short sound on entrances and transitions. Do not use a game-like reveal sting.
- Create `sfx_timeline.json`, a list of events with time in seconds from the start of the voice. Available sounds are `pop`, `splash`, `whoosh`, and `woodhit` in `assets/sfx`:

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
  - Instead of a sound timeline, you can pass `voice_timing.json` or `captions.json` to place a whoosh at the start of every line or caption.
  - Without a timeline, `python scripts/build_sfx.py voice.wav sfx.wav` uses `voice_timing.json` beside the voice file, or else in the current directory. Use `[]` as the timeline for a silent effects track.
- Then mix:
  `python scripts/mix.py voice.wav sfx.wav mix.wav 0.70`
- `scripts/make_sfx.py` can write simple whoosh, pop, wood-hit, and splash sounds if no sound library is available.

## Export and check

`python scripts/assemble.py frames/%05d.jpg mix.wav output.mp4`

Check before delivering:

- File is 1080×1920, display aspect 9:16, 30 fps.
- First frame and a frame from every scene: no top bar, no border, picture reaches all four edges.
- Captions sit around y=1460, not down at the bottom.
- Motion is separate pieces, not a slideshow.
- The art looks like painted vintage book illustrations with cream-rimmed printed stickers, not flat cartoon pieces on a solid color.
- Repeated buildings or objects are different drawings, and every prop sits where it belongs.
- Each transition is a quick sweep, about a third of a second, and the wipe object does not stay over the subject.
- No caption leaves one word alone on a line.
- Each scene shows what the narration says at that moment.
- Voice is easy to hear. Animation sounds are quieter than the voice, about 70%. No music unless requested.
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

Deliver the MP4 together with the caption, the description, and the thumbnail. Say what topic it covers and note any scene that still looks weaker than the rest.

## Do not

- Do not add a branded header.
- Do not letterbox or leave a margin.
- Do not put captions at the bottom.
- Do not add music by default.
- Do not make a multi-part series.
- Do not present a sequence of still images as this style.
