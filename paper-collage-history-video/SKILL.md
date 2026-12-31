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
- Keep the phrase timings. Every entrance is placed on the words it illustrates.
- Burn captions. Do not leave the video without them.

## Picture rules

Canvas: **1080×1920, 9:16, 30 fps**. The scene fills the frame edge to edge.

- **No top bar.** No title strip, no channel name, no category label.
- **No frame.** No border, no colored margin, no strip of empty background along the top, bottom, left, or right. Ground, water, map, or sky must reach the edges. If a paper layer has a transparent edge, extend that layer so the gap is covered.
- Paper-collage look: visible paper grain, cream cut-paper rim around figures and props, soft shadow under each piece, flat illustrated color, not photoreal.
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
- White serif, with one gold italic keyword. Mark that keyword with `*asterisks*`.
- Centered horizontally, **vertical center at y=1460** of 1920. Do not place them near the bottom edge, where the app interface covers them.
- Use `draw_caption` from `scripts/captions.py`.

Render frames to `frames/%05d.jpg`. If you change the layout, render into a new folder. Do not reuse old frames.

## Sound

- No background music unless the person asks for it. Music was rejected as annoying.
- Voiceover at **100%**, its full recorded level.
- Animation sounds at **70%** of the voice. These are the whooshes, pops, paper hits, and splashes on the moves.
- Put a short sound on entrances and transitions. Do not use a game-like reveal sting.
- Build `sfx.wav` on the same timeline as the voice, then:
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
   - First line is the hook, the same strange fact the video opens on.
   - Then one or two sentences with the payoff.
   - End with 3 to 5 relevant hashtags. No call to action unless asked.
   - Keep it short enough to read without expanding, about 2 to 4 lines plus hashtags.

2. **Description** (`description.txt`). A fuller summary for YouTube or a post that needs more context.
   - 120 to 220 words.
   - Tell the story in order: setup, cause, event, consequence.
   - Use only facts that are in the script or that you checked.
   - Plain sentences. No hashtags required.

3. **Thumbnail** (`thumbnail.jpg`), 1080×1920.
   - Use a strong frame from the video, with the burned-in narration caption removed. Render that moment again without captions if needed.
   - Show the hero subject clearly: the ship, the object, the place.
   - Add a paper card with 2 to 4 huge words, the topic name or the hook. Use a heavy font such as Anton. Dark brown and red-brown text on a cream paper card, with a thin brown border and a soft shadow.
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
