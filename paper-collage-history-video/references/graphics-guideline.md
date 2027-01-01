# Guideline for the agent: paper-collage reel graphics, backgrounds and elements

Give this whole file to the agent and tell it: update the paper-collage-history-video skill with this, then follow it for every reel. This is exactly what changed between the first Kandy train reel (poor graphics, user asked "why the graphics are so poor") and the beautiful remake (user said "wow").

## The one-sentence change

**Before:** scenes were drawn in code with flat shapes, only the hero train was a generated image.
**After:** every scene is a generated detailed paper-collage background plate, and every moving element is a generated detailed cut-out animated over that plate. Code only animates, shadows, labels, captions and simple effects — code never draws the scenery or subjects.

If you remember nothing else: **generate the beauty, code the motion.**

## Before vs after, exactly

| Part | Poor version (do NOT do this) | Beautiful version (do this) |
|---|---|---|
| Backgrounds | Flat colour + code-drawn triangle mountains, silhouette trees, empty sky | One generated full-scene plate per story beat, rich detail in every layer |
| Scenery detail | One flat layer, no stonework/terraces/rooftops | Three depth layers: detailed foreground plants, detailed midground, detailed background landscape, individual trees, terraces in rows, stone arches, tiled roofs |
| Subjects | Train generated; bullock/workers/houses drawn or crude cut-outs, bullock read as a sheep | Train, workers, bullock+cart all generated detailed cut-outs; bullock regenerated as "humped zebu bullock" until it read instantly |
| Map | Narrow stylised teardrop blob | Traced real lon/lat outline, cream rim, layered greens, texture speckles, hill contour rings, labelled pins, dotted route |
| Depth | Everything on one flat plane | Torn cream paper edges + soft shadow between layers + parallax drift of the plate behind the moving pieces |
| Motion | Pieces moved over a static flat background | Plate drifts slowly, pieces slide/drop/pop staggered on the spoken words, steam/birds/leaves/sleepers/labels micro-motion, paper-layer slide transitions |
| Checking | Rendered, then noticed weak scenes in the report | One full-size frame from EVERY scene checked on a contact sheet BEFORE rendering; crude scenes regenerated, never shipped |
| Music | (separate change, same period) no music | Matching instrumental music by default, low and ducked under voice |

## 1. Backgrounds — the plates (this is where the beauty comes from)

Generate **one plate per story beat**, vertical 9:16. Kandy remake plates: `colombo`, `ambepussa`, `coffee`, `cutting`, `incline`, `viaduct`, `station`, `kandy`, `tea`, `rust`, `final`. Name plates after the beat, keep them in `pieces_better/` or `plates/`.

### Plate prompt — use this template, fill only the bracket

> Vertical 9:16 full-bleed handcrafted layered paper collage scene of [SCENE WITH NAMED DETAIL], illustrated cut-paper style, visible paper grain and torn cream paper edges on every layer, soft shadows between paper layers, flat illustrated colour with rich detail in every layer — individual trees, stonework, rooftops, terraces, fields — three depth layers: detailed foreground plants, detailed midground, detailed background landscape, warm natural colours, the scene fills the frame edge to edge, no text, no letters, no border, no frame, no margin, no watermark.

### How to write the [SCENE] part — name the beauty, or you won't get it

Vague: "mountains and a train track" → flat empty scene.
Specific: "a stone railway viaduct with arches crossing a green valley in the Sri Lanka hill country, a tunnel mouth in a forested hillside, tea terraces in neat rows, layered forest" → beautiful scene.

For every plate, name in the prompt:
1. The main structure with its material and parts: "stone viaduct with arches", "station building with tiled roof and platform", "rock cutting with tunnel mouth".
2. The landscape in layers: foreground plants/flowers, midground fields/terraces/village, background forested hills/mountains, sky with paper clouds.
3. The surface detail: terrace rows, stonework, roof tiles, individual trees, river, path, fences.
4. The open space where the hero piece will travel: track, road, river or clearing must be in the plate, empty, so the animated cut-out has somewhere to go. Do not bake the hero train/person/animal into the plate if it needs to move — generate it separately as a cut-out. (Finale plate may include the hero already in scene.)
5. Place and period: "1860s Ceylon", "Sri Lanka hill country", so buildings, clothes and vegetation are right.

### Plate rules
- Full-bleed edge to edge. Reject any plate with a border, frame, margin, baked-in text/letters, watermark, flat triangle mountains, or large empty flat-colour areas. Regenerate, do not fix in code.
- Warm natural colours, consistent across all plates in one video: same greens, same cream paper, same sky treatment, so scenes feel like one world.
- In code: scale plate to 1160×2048 on the 1080×1920 canvas, slow parallax drift `x = -40 + 18*sin((t-seg_start)*0.35)`, `y = -64 + 12*cos((t-seg_start)*0.28)`.
- Transition: next plate slides in as a paper layer over 0.6s, ease-out-cubic, 16px dark paper-edge shadow rgba(60,40,20,110) on the leading edge. No crossfades, no whole-frame zoom.

## 2. Elements — the cut-outs (everything that moves)

Generate hero object, people, animals, vehicles each **alone**.

### Cut-out prompt — use this template

> A handcrafted paper cut-out sticker of [SUBJECT WITH DISTINGUISHING FEATURES, side view], illustrated collage, visible paper texture, cream paper border, isolated on a plain flat background, no text, no frame.

- Name distinguishing features: "humped zebu bullock pulling a wooden cart loaded with coffee sacks", "1860s steam locomotive with tall chimney and cowcatcher", "railway workers carrying a wooden sleeper". Generic names give ambiguous animals/people.
- Cut out with `scripts/cutout.py`, check on a checkerboard, reject halos, leftover background, rectangular cards.
- Subject must read instantly at phone size. If it could be mistaken for something else (bullock/sheep), regenerate. Never ship an ambiguous piece and note it as a "weaker scene" — fix it.
- Reuse the same hero cut-out across all scenes, mirror it to face the direction of travel. Never regenerate it mid-move; pieces keep the same drawing while they move.
- Soft shadow under every piece in code: pad 34px, shadow from alpha at 32% opacity, offset (+9,+13), Gaussian blur 9. Without this, pieces look pasted flat; with it, they sit on the paper world.

## 3. Fonts and text — exact

Bundle in `assets/fonts/`: `SourceSerifPro-Regular.ttf`, `SourceSerifPro-It.ttf`, `SourceSerifPro-Bold.ttf`. Fallback DejaVu Serif family only.

- Captions: Source Serif Pro Regular, size 64 (shrink to 44 if >2 lines), max width 960, line height 1.22×, centred, vertical centre y=1460 of 1920, warm white (250,246,236), one gold italic keyword (232,184,75, Source Serif Pro Italic, marked *asterisks*), stroke 2px (40,24,12,150), shadow (+3,+5) black 170 alpha blur 5. Phrases 3–7 words, timed to narration.
- Labels: Source Serif Pro Bold size 44–46, cream paper card fill (238,226,196) with paper texture, ink (70,40,22), border (120,80,45) 3px, rounded radius 10–12, padding x30 y14. Pop in ease-out-back overshoot 1.7 over 0.55s + idle bob 4px.
- Thumbnail card: same label style, size 92, 2–4 huge words, upper third.
- No text baked into generated plates or cut-outs. All words are added in code as labels/captions, so they stay sharp and correct.

## 4. Animation — motion over the plates

- Separate pieces slide/drop/pop in staggered, timed to the exact spoken words (voice phrase timings), ease-out-back overshoot then settle.
- Hero piece travels: train slides/climbs/crosses the bridge along the track in the plate, shrinking slightly with distance, rotating a few degrees on inclines (e.g. 24° on the steep climb, 5–9° elsewhere).
- Micro-motion everywhere, nothing still >~3 seconds: idle bob, drifting clouds, birds (simple arcs), blurred steam puffs rising/growing/fading, falling leaves, sleepers/labels/pins popping in sequence 0.5s apart, dotted route drawing progressively (red dots 190,44,36, cream outline, 34px spacing).
- Code-drawn effects are fine ONLY for: sky/ground support layers, steam, birds, dots, leaves, shadows, labels, captions, map texture. Never for mountains, trees, houses, animals, people, vehicles or scenery.

## 5. Map scene

- Trace the real outline from lon/lat points (Sri Lanka example: 23 points clockwise from Jaffna), project to canvas, cream rim polygon slightly larger under layered-green land polygon, ~2,600 texture speckles clipped to land, contour rings for hills, ocean gradient with wave arcs.
- Pins pop at labelled places, dotted route draws between them, tiny hero piece follows the route.
- Check the shape against real geography. A recognisable shape with labels beats a pretty blob every time.

## 6. Quality gate — mandatory, this is what stops poor graphics shipping

1. Before rendering the full video, render one frame from EVERY scene at full 1080×1920, at ~62% through each segment, and build a contact sheet.
2. Look at every frame full-size, not just the contact sheet. Reject and regenerate any scene with: flat code-drawn shapes, triangle mountains, empty areas, ambiguous animal/person, blob map, border/frame, baked-in text, hero piece floating with no shadow, captions covered or at the bottom.
3. Only render the full frame sequence after every scene passes.
4. After assembling, extract frames across the whole video including transitions and check again. Verify ffprobe: 1080×1920, 9:16, 30fps.
5. Report any remaining weaker scene plainly — but the goal is that the quality gate means there isn't one.

## 7. Sound, script, publishing (unchanged, keep)

- Script 60–90s, 140–210 words, fact-checked, open inside the situation, end on consequence.
- Voice Kokoro am_michael speed 0.95, 100% level, phrase timings kept.
- Matching instrumental background music by default, calm, matching topic/place/mood, no vocals, no phonk unless asked, low and ducked under narration (~-34 dBFS RMS in pauses), fade in/out, thin for sombre sections. Animation SFX 70% of voice.
- Deliver MP4 + caption.txt + description.txt + thumbnail.jpg together.

## Checklist for the agent before delivering

- [ ] One generated plate per scene, named detail in every prompt, no text/border/frame in any plate
- [ ] Every moving element a generated cut-out, reads instantly, checkerboard-checked, soft shadow in code
- [ ] Three detailed depth layers in every scene, no flat triangle mountains, no empty flat areas
- [ ] Map traced from real geography, labelled
- [ ] Source Serif Pro fonts, captions y=1460 gold keyword, cream paper labels
- [ ] Parallax plate drift, paper slide transitions, staggered pop-ins on spoken words, micro-motion, nothing still >3s
- [ ] Full-size frame from every scene checked before rendering, contact sheet made
- [ ] 1080×1920, 30fps, full-bleed, no top bar/frame/logo
- [ ] Voice clear on top, matching music ducked underneath, SFX 70%

## Pacing and hooks (added 2027-01-01 after user criticism)

Beautiful is not enough — the tourism/cinnamon reels held scenes 10-20s and bored the viewer. Rules: hook in first 2 seconds (surprising claim + hero + label), visual change every 2-4s, plate holds max ~5s with new element every 2-3s, cut on caption phrases not sentences, 18-25 visual beats per reel, pattern interrupt every 7-10s (question/number/map pin/comparison/scale-up), short script lines 8-14 words, obvious motion not just drift, pacing check listing segment durations before rendering.

## Attention elements (added 2027-01-01)
Every concrete mention gets its own element popping in on the spoken words: place/town/village → Sri Lankan railway station name board or road sign with that name, authentic local style, researched; named person → search reference, make paper cut-out element of that actual person + name label, never generic; object/number/date → cut-out or big paper card. Always be adding — an attention element for almost every phrase. Signs and people are the pattern interrupts that keep attention.
