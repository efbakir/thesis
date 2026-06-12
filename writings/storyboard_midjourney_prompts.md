---
title: Storyboard — Midjourney v7 prompt sheet for the 32-shot documentary
purpose: One copy-pasteable prompt per shot from chapter4_film_treatment.md §4. All prompts share a fixed style suffix and reference the same --sref anchor for visual consistency across the storyboard.
usage: Step 1 — generate the style anchor below and replace ANCHOR_CODE everywhere with the resulting --sref code. Step 2 — generate the character reference and replace CHARACTER_URL on the shots listed in the Character Lock section. Step 3 — paste each shot prompt into Midjourney in order. Step 4 — pick best of 4, drop into the storyboard PDF with the caption text shown below each.
---

# Midjourney v7 — 32-shot storyboard prompt sheet

## What changed in this revision (2026-05-18)

After reviewing the first batch of 31 generations in `nil-storyboard-images/`, six shots were rewritten to fix content drift, and a new **Character Lock** section was added to fix inconsistent hand age across close-ups.

**Prompts edited:**
- **Shot 5** — was generating wide arterial street with cars; rewritten for narrow car-free alleyway
- **Shot 8** — was generating cozy café with string lights and plants; rewritten for austere minimal café
- **Shot 19** — was generating outdoor mailbox at night; rewritten for indoor storefront button extreme close-up
- **Shot 20** — was generating two people at outdoor kiosk; rewritten for solo indoor wall-mounted thermal printer
- **Shot 30** — was generating still life with swimming pool visible; rewritten for provincial Turkish apartment kitchen
- **Shot 31** — same provincial-no-luxury guardrails added preventatively (the still life follows shot 30 visually)

**New section added:** Character Lock — generates a single male Refusenik reference once, then locks his hands and figure across every close-up via `--cref`. Fixes the "old hands in some shots, young hands in others" problem.

## Global modifiers (appended to every prompt)

```
--ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

- `--ar 16:9` — cinematic widescreen; will translate to video later
- `--v 7 --raw` — v7 in raw mode (less stylization, more documentary)
- `--stylize 150` — low stylization, photographic
- `--chaos 0` — no variation
- `--sref ANCHOR_CODE` — replace with your locked style code (see Step 0)

## Global style cues (threaded in every shot)

> *cinematic documentary still, soft natural light, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, contemporary editorial, Aesop / Dieter Rams aesthetic, no text on screen*

## Refusenik wardrobe (consistent across all shots where body is visible)

> *contemporary muted clothing — beige overcoat, dark trousers, low boots; mostly back to camera or hands/feet only*

## Character lock — Refusenik consistency across all hand and figure shots

The Refusenik is **one specific man**. In the first batch of generations, his hands drifted between old-man hands and young-man hands across close-ups, which breaks the film. Fix is two-part: (a) bake a precise character description into every relevant prompt, (b) lock him with `--cref` from a generated reference image.

**Character description (this exact wording goes into every shot that shows him or his hands):**

> *the Refusenik: a contemporary man, late thirties to early forties, lean build, short dark hair, warm-neutral skin tone, lean adult male hands, no rings, no watch, no jewelry, no visible tattoos*

### Step 0a — Generate the character reference (do this once, before any hand or figure shot)

This image is for reference only — you will never put it in the storyboard. Its only job is to give Midjourney a face/build/hand to anchor to.

```
Three-quarter portrait of a contemporary man, late thirties to early forties, lean build, short dark hair, warm-neutral skin tone, plain beige wool overcoat over dark trousers, low brown leather boots, no rings, no watch, no jewelry, no visible tattoos, neutral unsmiling expression, hands visible at sides showing lean adult male fingers, soft natural side light, plain off-white wall background, editorial documentary still, 35mm film grain, anamorphic lens, Aesop / Dieter Rams aesthetic --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

Pick the best of 4. Right-click the image → "Copy Image Address" → save the URL. Replace `CHARACTER_URL` everywhere below with that URL.

### Apply `--cref CHARACTER_URL` to these shots

Append `--cref CHARACTER_URL --cw 100` to the end of these prompts only (after `--sref ANCHOR_CODE`). `--cw 100` is the strongest character weight — locks face, build, and hands at once.

**Hand-only shots (cref is critical here — fixes the old-vs-young hand drift):**
2, 4, 7, 9, 13, 18, 19, 20, 21, 22, 23, 28, 30, 32

**Figure shots (back / three-quarter):**
6, 8, 11, 12, 24, 25, 26, 27

**Do NOT add `--cref` to these** (no people, character reference would confuse the style):
1, 3, 5, 10, 14, 15, 16, 17, 29, 31

If a hand shot still drifts toward different age/build after the cref, lower `--cw` to 50 instead of 100 — that loosens the lock so Midjourney follows the rest of the prompt more, while still anchoring to the character.

---

## Step 0 — Generate the style anchor first

Run this prompt. Pick the best of the 4. React with the envelope emoji in your Midjourney DM to get the `--sref` code. Save it. Replace `ANCHOR_CODE` everywhere below.

```
A wide static shot of a clean minimalist kitchen counter at morning, a single glass of water, a closed paper notebook, a closed laptop, ambient light from the left, muted off-white walls, contemporary editorial documentary still, 35mm film grain, anamorphic lens, shallow depth of field, warm muted palette, Aesop / Dieter Rams aesthetic, intimate framing, no people, no text on screen --ar 16:9 --v 7 --raw --stylize 150 --chaos 0
```

Why this one: it has every style anchor element (palette, light, lens feel, object register) and no character to mislead the style lock.

---

# ACT 1 — The held position (0:00–2:30)

### Shot 1 · 0:08 · AI

**Prompt:**
```
Closed window with thin sheer curtains catching soft morning light, faint silhouette of a provincial Turkish urban skyline behind glass, low sun behind buildings pressed close together, muted off-white interior walls, slow contemplative cinematic documentary still, 35mm film grain, anamorphic lens, warm muted palette, Aesop / Dieter Rams aesthetic, no people in frame --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Morning. Light through curtains. The world outside is provincial, pressed close.*
**VO (0:15):** "I do not know what time I woke up. I did not check."

---

### Shot 2 · 0:06 · Real

**Prompt (for reference frame; actual shot self-recorded):**
```
Close-up of hands on a cold metal kitchen tap, water flowing softly, no face visible, contemporary minimal kitchen, soft natural light from the side, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, Aesop / Dieter Rams aesthetic --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Hands on a cold tap. The body is data, not metric.*

---

### Shot 3 · 0:05 · AI (this is your style anchor)

**Prompt:**
```
Wide static of a clean minimalist kitchen counter at morning, a single glass of water, a closed paper notebook, a closed laptop, ambient light from the left, muted off-white walls, contemporary editorial documentary still, 35mm film grain, anamorphic lens, shallow depth of field, warm muted palette, Aesop / Dieter Rams aesthetic, no people, no text on screen --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *A glass of water. A closed notebook. A closed laptop. The objects do nothing.*
**VO (0:35):** "Some days are better than others. The body is not optimized. It is just here."

---

### Shot 4 · 0:08 · Real

**Prompt (for reference frame):**
```
Close-up of hands and feet putting on low brown leather boots near a wooden floor entryway, no face visible, contemporary minimal interior, soft natural side light, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, Aesop aesthetic --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Shoes go on. No camera in the head. No log entry.*

---

### Shot 5 · 0:10 · AI

**Prompt:**
```
Slow tracking shot moving forward through a narrow stone-paved alleyway in a provincial Turkish town at mid-morning, the alleyway is barely two meters wide, weathered residential walls pressed close on both sides, no cars, no vehicles of any kind, no road markings, no traffic infrastructure, no people in foreground, soft light filtering down through buildings from the left, low camera angle just above ground level, walking pace movement forward, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, contemporary editorial documentary, Aesop / Dieter Rams aesthetic --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *A walk through narrow streets. Sunset occluded. Buildings press close.*
**VO (1:05):** "The buildings here are close to each other. The sunset is occluded. I have not unpacked the books because I do not yet know if this is permanent."

---

### Shot 6 · 0:12 · Real

**Prompt (for reference frame):**
```
Refusenik figure sitting at a small café table, back to camera, facing a plain wall, beige overcoat on the chair behind, earbuds in, contemporary minimal café interior, soft natural window light from the left, mostly empty café, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *At a café table. Earbuds in. No music heard. Back to the room.*

---

### Shot 7 · 0:08 · Real

**Prompt (for reference frame):**
```
Close-up of a paper notebook being opened on a small wooden café table, a pen beside, hands visible, no face, no writing yet, contemporary minimal café setting, soft natural light, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Notebook opens. A pen. The page is blank.*

---

### Shot 8 · 0:10 · AI

**Prompt:**
```
Wide interior of a small austere minimalist café at mid-morning, plain off-white walls, exposed concrete or pale stone floor, simple unadorned wooden tables, no decorative plants, no string lights, no fairy lights, no hanging decoration, no warm hipster styling, only soft natural daylight from a side window, camera positioned at the back wall looking toward the front of the café, the Refusenik in foreground (a contemporary man, late thirties, lean build, short dark hair, beige overcoat) sitting at a table with back to camera facing the wall, earbuds in, paper notebook open, mostly empty café with at most one other patron in soft distant focus, restrained editorial documentary, Aesop / Dieter Rams retail aesthetic, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *The café from behind. The Refusenik is in foreground, still. The room moves around them.*
**VO (1:40):** "I used to track everything. Sleep. Steps. Recovery. I do not anymore. I still log at the gym. I still keep a notebook. The tools that work, I keep. The story they sell, I do not."

---

### Shot 9 · 0:08 · Real

**Prompt (for reference frame):**
```
Close-up of hands writing slowly in a paper notebook on a wooden café table, no face, deliberate pen movement, contemporary minimal café setting, soft natural light from the left, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Hands write. Slow. Deliberate. No second person addressed.*
**VO (2:10):** "Knowing what you want is the only defense. Without it, every shiny thing pulls you everywhere."

---

### Shot 10 · 0:10 · AI

**Prompt:**
```
Long slow tracking shot moving forward toward a plain unoccupied wall in soft daylight, the wall has subtle texture of old plaster with one small imperfection, no decoration, no subject in frame, the wall fills the final framing, contemporary minimal interior, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, contemplative cinematic documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *The wall comes closer. "Facing the wall" externalized as approach.*

---

# ACT 2 — The encounter (2:30–5:00)

### Shot 11 · 0:12 · AI

**Prompt:**
```
Slow tracking shot from behind a Refusenik figure walking down a quiet provincial Turkish urban street, back to camera, beige overcoat, dark trousers, low boots, camera following at walking pace three meters behind, late morning light, buildings close on both sides, street narrowing toward vanishing point, no vehicles, no other people, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *The walk away from the café. Back to camera. No phone in hand. Arms at sides.*

---

### Shot 12 · 0:10 · AI

**Prompt:**
```
The same Refusenik figure from behind in beige overcoat walking toward a quiet austere storefront, single mark in window reading NIL in austere serif typography on white, empty interior visible with three small boxes on a low shelf in soft focus, late morning light, narrow provincial Turkish street, no other people, slow approach, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *A storefront. The mark reads NIL. The Refusenik approaches without hesitation.*

---

### Shot 13 · 0:08 · Real

**Prompt (for reference frame):**
```
Close-up of a hand opening the door of a quiet austere storefront, NIL mark visible in serif typography on the glass, white frame, soft natural light, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *The door opens. No bell. No greeting expected.*

---

### Shot 14 · 0:15 · AI

**Prompt:**
```
Slow pan across the interior of an empty minimalist storefront, off-white walls, on the left a low pale shelf with three small empty boxes labeled DAILY GOAL, RECOVERY, FOCUS in austere serif typography, center a low wooden table with a single open paper foldout manifesto, right a back wall with a small thermal printer mounted at chest height with a single push button and a printed sign reading NIL, no people, soft natural light from window behind camera, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, Aesop / Dieter Rams retail aesthetic --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Inside. Empty boxes on a shelf. A manifesto on a table. A printer on the back wall.*

---

### Shot 15 · 0:08 · Real

**Prompt (for reference frame):**
```
Close-up of an empty minimalist box on a low pale shelf, label reads "DAILY GOAL" in austere serif typography on the top, "None inside." in smaller text below, off-white box on off-white shelf, soft natural light, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, Aesop product photography --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *DAILY GOAL — None inside. The box is the most accurate object NIL makes.*

---

### Shot 16 · 0:08 · Real

**Prompt (for reference frame):**
```
Close-up of an open printed manifesto foldout on a low wooden table in a minimalist storefront, single column of austere serif typography visible, paragraph beginning "A Statement on Nothing" readable, uncoated paper stock, soft natural light, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *The manifesto. "A Statement on Nothing." Single column, austere.*

---

### Shot 17 · 0:10 · Real

**Prompt (for reference frame):**
```
Static shot of a small thermal printer mounted on an off-white wall at chest height, a single round white push button below it, a small printed sign above reading NIL in austere serif typography, no people, soft natural light from the side, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, industrial restraint, Dieter Rams aesthetic --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *The Adequacy Receipt Machine. One button. One output.*

---

### Shot 18 · 0:06 · Real

**Prompt (for reference frame):**
```
Close-up of a hand reaching slowly toward a round white push button mounted on a wall below a small thermal printer, no face visible, contemporary minimal storefront interior, soft natural light, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *A hand reaches. No deliberation. No ceremony.*

---

### Shot 19 · 0:04 · Real

**Prompt (for reference frame):**
```
Extreme close-up of an adult male index finger pressing a small round flat white push button mounted on a plain off-white interior wall, the lean male hand belongs to a man in his late thirties to early forties, no rings, no watch, no jewelry, no tattoos, the instant of contact captured, no face visible, indoor minimalist storefront setting, no outdoor elements, no mailbox, no doorbell, no exterior architecture, soft natural daylight from a side window, warm muted palette, 35mm film grain, anamorphic lens, very shallow depth of field, intimate macro framing, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE --cref CHARACTER_URL --cw 100
```

**Caption:** *The press. The click.*

---

### Shot 20 · 0:15 · Real

**Prompt (for reference frame):**
```
Close-up of a small white wall-mounted thermal printer engaged on a plain off-white interior wall inside a minimalist storefront, a paper receipt feeding out slowly from the bottom of the printer, mechanical motion captured mid-print, the printer mechanism is the sole subject, absolutely no people in frame, no hands, no second person, no faces, no outdoor setting, no mailbox, no kiosk exterior, indoor minimalist NIL storefront only, soft natural daylight from a side window, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, editorial documentary, Dieter Rams industrial restraint --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *The printer engages. The receipt feeds out. Mechanical, foregrounded.*

---

### Shot 21 · 0:08 · Real

**Prompt (for reference frame):**
```
Close-up of two hands tearing a thermal-printed receipt off a wall-mounted printer cleanly, no face, contemporary minimal storefront interior, soft natural light, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Hands tear the receipt off.*

---

### Shot 22 · 0:10 · Real

**Prompt (for reference frame):**
```
Close-up of two hands holding a small thermal-printed receipt, the text on the paper visible reading "NIL — You have already done enough today." in austere serif typography, no face, contemporary minimal storefront interior, soft natural light from above, warm muted palette, 35mm film grain, anamorphic lens, very shallow depth of field, intimate framing --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *"You have already done enough today." The receipt is read once.*

---

### Shot 23 · 0:06 · Real

**Prompt (for reference frame):**
```
Close-up of two hands folding a small thermal-printed receipt and placing it into the inside pocket of a beige overcoat, no face, contemporary minimal interior, soft natural light, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Folded. Pocketed. No second reading.*

---

### Shot 24 · 0:08 · AI

**Prompt:**
```
Wide static shot of a quiet austere storefront exterior from across a narrow provincial Turkish street, NIL mark visible in window, Refusenik figure exits the door in beige overcoat with back to camera, pauses briefly on the threshold, then walks away to the left out of frame, late morning light, no other people, no vehicles, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Exit. No transformation visible.*

---

# ACT 3 — The continuation (5:00–7:00)

### Shot 25 · 0:12 · AI

**Prompt:**
```
Slow tracking shot from behind the Refusenik figure walking home through a provincial Turkish urban street in late afternoon light, back to camera, beige overcoat, dark trousers, low boots, arms at sides, no phone, buildings bathed in low golden light on one side and deep shadow on the other, no other people, no vehicles, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, contemplative editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *The walk home. The receipt is in the pocket. The day is unchanged.*
**VO (5:10):** "The receipt does not change anything. It is not a permission slip. It is not a verdict. It is what NIL gives because nothing else is required."

---

### Shot 26 · 0:08 · Real

**Prompt (for reference frame):**
```
A worn apartment door opens, the Refusenik figure enters in beige overcoat from behind, late afternoon light from the hallway, contemporary provincial Turkish apartment interior, dim warm light inside, no other people, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Home. The door opens onto another interior.*

---

### Shot 27 · 0:10 · Real

**Prompt (for reference frame):**
```
The Refusenik figure standing half-turned away in a dim provincial Turkish apartment interior, beige overcoat half off, listening, the suggestion of a mother's voice from another room implied (no second person visible), soft warm low light from a single window, contemporary domestic minimalism, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Inside. The mother's voice from another room. No response.*
**VO (5:45):** "My mother says: five years there, two years there, when will it end. I do not respond. I close the door behind me quietly."

---

### Shot 28 · 0:06 · Real

**Prompt (for reference frame):**
```
Close-up of a hand closing a wooden interior door quietly in a dim provincial Turkish apartment, no face, no anger in the gesture, soft warm low light, contemporary domestic minimalism, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *Closes a door. Quietly. No sigh.*

---

### Shot 29 · 0:10 · AI

**Prompt:**
```
Slow static interior shot looking out a window from inside a dim provincial Turkish apartment at late afternoon, the sunset partially occluded by neighboring buildings pressed close, the window is the only light source in the room, no people in frame, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, contemplative cinematic documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *The window. Sunset occluded. The room dims.*

---

### Shot 30 · 0:12 · Real

**Prompt (for reference frame):**
```
Close-up of a lean adult male hand (man in his late thirties, no rings, no watch, no jewelry) placing a small folded thermal receipt onto a plain wooden kitchen table next to a clear glass of water, slow deliberate placement, modest provincial Turkish apartment kitchen interior, simple unadorned domestic setting, plain off-white walls behind, no swimming pool, no exterior view, no luxury elements, no vacation register, no resort styling, soft warm low side light from a small window, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE --cref CHARACTER_URL --cw 100
```

**Caption:** *The receipt is set down. Next to a glass of water.*
**VO (6:15):** "The receipt is on the table. The water is in the glass. Neither of them is doing anything. I am also not doing anything."

---

### Shot 31 · 0:08 · Real

**Prompt (for reference frame):**
```
Static close-up of a small folded thermal receipt resting on a plain wooden table beside a clear glass of water, the receipt is doing nothing, the glass is doing nothing, no people in frame, no hands, modest provincial Turkish apartment kitchen interior, simple unadorned domestic setting, plain off-white walls behind, no swimming pool, no exterior view, no luxury elements, no vacation register, no resort styling, soft warm low light from the left, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, contemplative still life, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *The receipt does nothing. The glass does nothing. The room holds.*

---

### Shot 32 · 0:10 · Hybrid

**Prompt:**
```
A hand reaches into frame from the right and touches a small lamp switch on a low wooden side table, the lamp turns off, the contemporary minimalist provincial Turkish apartment room dims to soft ambient afterlight from a window, the hand withdraws, no face, warm muted palette, 35mm film grain, anamorphic lens, shallow depth of field, intimate framing, editorial documentary --ar 16:9 --v 7 --raw --stylize 150 --chaos 0 --sref ANCHOR_CODE
```

**Caption:** *A lamp turns off. The room dims. The day was complete.*
**VO (6:45):** "Today did not require me to optimize. The day was complete."

---

### Shot 33 · 0:08 · End title

Not an AI shot — typeset directly in your editor / Figma:

```
NIL — Already enough.
```

Black background, austere serif (the NIL brand font, once locked from the brand identity sheet). Held in silence for 8 seconds. Fade.

---

# Storyboard layout suggestion (for the PDF you'll hand in)

- **One spread per act** (A3 landscape, three spreads → six pages including covers)
- **Spread 1 — Act 1**: 10 frames in a 5×2 grid, each frame ~~70mm wide. Caption below each frame in body text (the captions above).
- **Spread 2 — Act 2**: 14 frames. Use a 7×2 grid or break across two spreads if too cramped.
- **Spread 3 — Act 3**: 8 frames + the end title.
- **Each frame**: shot number top-left, R/A/H tag top-right, length bottom-right. Caption below in 8–9pt serif.
- **VO callouts**: where a shot has a voiceover, drop the VO line in italic gray below the caption.

If the storyboard needs to be tighter, drop to the **defense cut** subset (per film treatment §8): shots 1, 6, 9, 11, 12, 14, 15, 18, 19, 20, 21, 22, 23, 27, 30, 31, 32 = 17 frames. One spread, 17 frames in a 6×3 grid (or similar) with the end title.

---

# If you hit consistency drift

- **Symptom**: shot 14 (storefront interior) doesn't match shot 11 (street).
- **Fix order**:
  1. Confirm `--sref ANCHOR_CODE` is on the prompt
  2. Add or strengthen the style suffix on the drifting prompt
  3. Re-roll with `--repeat 4` (or just regenerate)
  4. If it still drifts, generate a **secondary --sref** specific to that environment (e.g. a street-only anchor and an interior-only anchor), and apply per-environment

**If the Refusenik's wardrobe drifts** between shots: generate one front-facing reference image of the figure once (you'll never show it in the film), get its `--cref` URL, and add `--cref [URL]` to shots 11, 12, 24, 25 specifically.
