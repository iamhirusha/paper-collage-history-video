---
name: paper-collage-history-video
description: Use when making a vertical paper-collage history reel, or when someone asks for topic ideas, a script, or a video in this handcrafted cut-paper style.
---

# Paper-collage history video

Make one standalone vertical reel that looks handcrafted: separate paper pieces that slide, drop, pop, and assemble, timed to a calm narrated story. This is not a slideshow of finished pictures, and not a Ken Burns zoom over stills.

Any agent can follow this file. The helper scripts sit in `scripts/`.

## Start of every job

1. If the person has not named a topic, ask one question: **What topic do you want the video about?** Do not start generating until they answer, unless they already asked for suggestions.
2. If they ask for suggestions, give 8 to 12 ideas before making anything. Cover the kinds of topics this style suits: a turning point in history, a famous event, how something was built or moved, a vehicle, a meal, a city. Each idea is one line: the topic, plus the question the video answers. Then ask which one to make.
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
  - Timing within each line is estimated from the number of letters and digits in each phrase. A line shorter than 3 words stays as one caption.
- Keep the phrase timings. Every entrance is placed on the words it illustrates.
- Burn captions. Do not leave the video without them.

## Picture rules

Canvas: **1080×1920, 9:16, 30 fps**. The scene fills the frame edge to edge.

- **No top bar.** No title strip, no channel name, no category label.
- **No frame.** No border, no colored margin, no strip of empty background along the top, bottom, left, or right. Ground, water, map, or sky must reach the edges. If a paper layer has a transparent edge, extend that layer so the gap is covered.
- Paper-collage look: an old book page or scrapbook, not a flat cartoon. Visible aged paper grain, stains, and fiber. Figures and props look like printed illustrations cut from a book and stuck on as stickers: cream paper rim, soft shadow, slight uneven cut edge.
- Backgrounds are aged paper, painted paper, wood, cloth, or a printed scene with depth and texture. Do not use a flat solid color field, simple geometric clouds, or clip-art shapes.
- Palette is muted and vintage: warm browns, faded reds, dusty blues, cream. Avoid bright poster colors and plastic-looking ice or water.
- Scrapbook details are welcome when they belong to the story: torn paper edges, a newspaper clipping, a small label, a stamp. Keep them as paper pieces, not decoration piled on for its own sake.
- Reject a piece if it looks like a simple cartoon, a vector icon, or a children's sticker sheet. Redraw it as a detailed vintage illustration before animating.
- Build each scene from layers, back to front: full-bleed paper background, rear scenery, main subject, secondary figures, foreground ground or water, labels.
- Pieces keep the same drawing while they move. Do not regenerate a piece mid-move.
- Reuse the hero object across scenes when the story has one, such as a tea chest, a ship, or a tool.

Allowed moves, smooth and eased, with a slight overshoot and settle:

- slide in from a side
- drop in from above or rise from below
- pop scale from small to full
- stagger arrivals so pieces land one after another
- map: pin drops, label pops, dotted route draws on, a ship or marker follows the route
- transition: one object scales up until it covers the frame, the next scene is already underneath, then the object shrinks away
- small idle bob or drift while a piece holds

Not allowed as the main motion: whole-frame zoom, crossfade between finished posters, or a still held for more than about 3 seconds with nothing moving.

## Making the pieces

Prefer an image model that can return a transparent PNG, such as Google Flow or Gemini with an image model that supports transparency. Generate each person, ship, building, and prop **alone**, as a paper cut-out sticker, with no text in the image.

Prompt shape:

> A handcrafted paper cut-out sticker of [subject], illustrated collage, visible paper texture, cream paper border, isolated on a transparent background, no text, no frame.

If the model cannot do transparency, generate the piece on a plain flat background and cut it out:

`python scripts/cutout.py raw.png cut.png`

Then check the PNG on a checkerboard. Reject leftover background, halos, and rectangular cards. A crowd must be separate people or a cut-out group with a paper rim, not a photo rectangle.

Background plates are full 1080×1920 paper textures with no lettering. Make paper skies, walls, and water with `scripts/paper.py` and `scripts/paperart.py`. Add all words later as labels or captions.

Labels are small paper cards: cream fill, brown serif text, thin border. Use `paper_label` in `scripts/labels.py`.

## Animation

Use `scripts/engine.py` for easing, paste, shadow, slide, drop, pop, and idle motion.

Write a scene function per beat. Composite in painter's order. After the scene is drawn, draw the caption. Do not paste a top bar.

Captions:

- Short phrases, usually 3 to 7 words, timed to the narration.
- Bold white serif, with one gold italic keyword, and a thick black outline so the words stay clear on snow, water, and busy collage. Mark that keyword with `*asterisks*`.
- Centered horizontally, **vertical center at y=1460** of 1920. Do not place them near the bottom edge, where the app interface covers them.
- Use `draw_caption` from `scripts/captions.py`. Load the generated file with `load_captions("captions.json")` and find the caption for a frame with `caption_at(caps, t)`.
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
- Voice is easy to hear. Animation sounds are quieter than the voice, about 70%. No music unless requested.
- Watch or sample the whole length, including transitions.

## Caption, description, and thumbnail

Every finished video also gets three publishing files. Make them after the picture and audio are checked.

1. **Post caption** (`caption.txt`). The short text that goes with the reel on Instagram, TikTok, Facebook, or YouTube Shorts.
   - Write one short line, a few words, clear and sweet. No hashtags unless asked.
   - Example: They threw the tea into the harbor.

2. **Description** (`description.txt`). A fuller summary for YouTube or a post that needs more context.
   - 120 to 220 words.
   - Tell the story in order: setup, cause, event, consequence.
   - Use only facts that are in the script or that you checked.
   - Plain sentences. No hashtags required.

3. **Thumbnail** (`thumbnail.jpg`), 1080×1920.
   - Use a strong frame from the video, with the burned-in narration caption removed. Render that moment again without captions if needed.
   - Show the hero subject clearly: the ship, the object, the place.
   - Add a paper card with 2 to 4 huge words, the topic name or the hook. Use the bundled heavy font `assets/fonts/Anton-Regular.ttf`. Dark brown and red-brown text on a cream paper card, with a thin brown border and a soft shadow.
   - Put the card in the upper third, not over the main subject, and keep it inside the center so a profile grid crop does not cut the words.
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
