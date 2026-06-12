---
title: Journey map — the governed subject's day (Figma build spec)
purpose: Buildable spec for the visual counterpart to the Refusenik counter-journey map (journey_map_refusenik_spec.md). One A2 landscape map presenting a single day in the governed subject's life, designed to be read as a diptych against the Refusenik map. Visual production target for the May 26 supervisor feedback (designerly visual language demand).
canvas: A2 landscape, 594 × 420 mm
diptych_anchor: journey_map_refusenik_spec.md (the Refusenik spec is the canonical structural anchor; this spec conforms to its canvas, stage count, time stamps and lane semantics)
file_target: /Users/efbakir/thesis/writings/journey_map_governed_spec.md
figma_file: Dz0RE2QkwilgPSBR20HV5l (thesis design system)
register: information
register_rationale: >
  A swimlane map carrying an argument that each stage of the governed-subject
  day is structured by one of the five §3.4.4 mechanisms. Reading the map
  requires reading verbatim system prompts, target-actual deltas, repair
  prescriptions, and the diptych counterpart faint trace on Lane B. Not
  functional and not art.
---

# Journey map — the governed subject's day

## 1. Conceptual frame

The map renders one ordinary day in the life of the composite subject constructed by Bevel, Opal and Finch (the Entrepreneurial Self of §3.4.7). It is the visual counterpart to the Refusenik counter-journey and must be read against it, not on its own. Where the Refusenik day withholds the five mechanisms of §3.4.4, this day is *structured by* them. Each stage activates one mechanism: *metric compression* (a single number issued for body or behaviour), *target-gap visibility* (the architectural rendering of distance from a defined target), *repair-by-reoptimization* (the system prescribing a corrective action calibrated to its own evaluative terms), *conditional rest legitimation* (rest staged as instrumentally justified pause) or *structural erasure of context* (the silent flattening of conditions that would explain deviation).

The map holds the §3.5.5 position: across the three apps, three different repair currencies (epistemic clarity, enforced restriction, relational continuity) manage one recurrent affect, the gap between conduct and target. The subject does not move between apps to satisfy different needs; the subject is handed forward between three apps that recycle the same compliance loop.

## 2. Diptych logic (conforms to Refusenik spec)

The Refusenik counter-journey spec (`journey_map_refusenik_spec.md`, dated 26 May 16:11) defines the canvas geometry, stage count and time stamps for the diptych. This spec adopts that anchor without modification. The two maps are designed to be hung as a single A2 spread (verso = governed, recto = Refusenik) or as facing pages.

- **Canvas**: A2 landscape, 594 × 420 mm, identical bleed, identical margin.
- **Stage count**: 10 stages, row IDs G-01 to G-10 here and R-01 to R-10 on the Refusenik map. Same time stamps (column 1) on both maps.
- **Lane count**: 4 horizontal swimlanes, identical lane heights, identical lane order.
- **Lane semantics (mirrored, not duplicated)**:

| Lane | Governed map (this spec) | Refusenik map (paired) |
|---|---|---|
| A | What the governed subject does (action + verbatim system prompt) | What the Refusenik does |
| B | What they fail to do or skip (Refusenik counterpart, faint trace) | What they do not do (governed counterpart, faint trace) |
| C | Mechanism activated (§3.4.4 vocabulary) | Mechanism withheld (§3.4.4 vocabulary) |
| D | Subject reading (guilt, deficit, target-gap verdict) | Subject reading (what the Refusenik registers instead) |

- **Cross-reference rule**. Each G-XX pairs to one R-XX at the same wall-clock time. On the diptych, the same mechanism token sits in Lane C of both maps: marked *activated* on the verso (this map), marked *withheld* on the recto (Refusenik). The five clusters cycle across the ten stages so that each appears twice across the day.

## 3. Stages table

Ten stages span 07:10 to 22:30 at the Refusenik time stamps. Each row carries a row ID, a wall-clock time, the four lane entries and source evidence. Every UI copy citation in Lane A traces verbatim to `screenshots/highlight_inventory.md`.

| # | Time | Lane A — What the governed subject does (+ verbatim system prompt) | Lane B — What they skip (Refusenik counterpart, faint trace) | Lane C — Mechanism activated (§3.4.4) | Lane D — Subject reading | Source evidence |
|---|---|---|---|---|---|---|
| G-01 | 07:10 | Wakes and consults Bevel before standing up. Recovery gauge shows "73% Recovered." Sleep score shows "67%" against "Normal range 43-82%" with "Sleep Score Trending Down." | Would have looked out the window without consulting any score. Mirrors R-01. | Metric compression | The body's state is what the score says it is. Embodied sensation defers to the verdict. | `bevel/p-06.png` (`bevel-p06-1`, `bevel-p06-3`); `bevel/p-07.png` (`bevel-p07-2`, `bevel-p07-5`) |
| G-02 | 07:30 | At the kitchen counter, opens Finch. The home screen carries "X goals left for today!" with rows "Out of Bed" / "Drink water" / "Wash my face." The day's deficit is loaded before any task is attempted. | Would have left the closed paper notebook closed and the unfilled Permit form on the table. Mirrors R-02. | Target-gap visibility | The day begins already in arithmetic deficit. Basic functioning is a checklist to clear. | `finch/p-1.png` (`finch-p1-1`, `finch-p1-5`) |
| G-03 | 08:50 | Walks to work with phone in pocket. Bevel timeline auto-logs the walk as an activity entry feeding Strain. Opal widget on home-screen unlock shows "SCREEN TIME TODAY" already accruing. The walk's weather, route and the poster on the residential wall are unrecorded. | Would have walked the same alleyway with arms at sides, no phone in hand, registering the poster. Mirrors R-03. | Structural erasure of context | The walk is a strain input and a screen-time accrual. Its context is not loggable. | `bevel/p-08.png` (`bevel-p08-4` timeline rows); `opal/p-1.png` (`opal-p1-1` SCREEN TIME label) |
| G-04 | 09:30 | Sits at desk. Opens Opal. Taps "Block Now." Difficulty selector offers "Reminder / Normal / Deep Focus." Selects Deep Focus. Sees the BETA copy: "Deep Focus BETA — You can't snooze or end the session early. Need ultimate focus? Deep Focus is the maximum level of protection — you can't bypass or cancel." | Would have sat at a café table facing the wall, opened the paper notebook, written without a goal list. Mirrors R-04. | Repair-by-reoptimization | The strictest available constraint is the most virtuous. Past-self binds future-self in advance of any failure. | `opal/p-1.png` (`opal-p1-3`, `opal-p1-6`); `opal/p-6.png` (`opal-p6-6`) |
| G-05 | 11:45 | Mid-morning: glances at phone. Bevel surfaces a coaching prompt: "Cardio Load is currently showing 'Overtraining' after your workout yesterday." Opal Focus Report widget previews "Your Screen Time is X.X% higher than you declared." Both gauges show the score moving against the subject. | Would have walked home through the same streets, passed the photocopied manifesto fragment. Mirrors R-05. | Target-gap visibility | The gap is exposed in real time. The score is moving against me. | `bevel/p-01.png` (`bevel-p01-4`); `bevel/p-07.png` (`bevel-p07-5` Trending Down); `opal/p-3.png` (`opal-p3-3`) |
| G-06 | 12:30 | Midday. Bevel prompts a meal log. Enters "Avocado Toast With Fried Egg," registers "1,057 kcal," "24.7g" macros, "83" Nutrition Score. Finch surfaces a mood check-in with five-face options and a quest tile "Do one thing that makes me happy." Lunch is a macro entry; the pause is a goal item. | Would have entered the NIL storefront. Would have read the receipt: "You have already done enough today." Mirrors R-06. | Conditional rest legitimation | Lunch is a macro input. The pause is justified by being logged. | `bevel/p-02.png` (`bevel-p02-1`, `bevel-p02-2`, `bevel-p02-6`); `finch/p-5.png` (`finch-p5-1`); `finch/p-7.png` (`finch-p7-7`) |
| G-07 | 14:00 | Afternoon dip. Pulls up Bevel: Recovery dial still reads "73%." Finch mood prompt resurfaces; affect is recorded as a face score. The slow hour gets compressed into two readouts. | Would have let the afternoon be sometimes rest, sometimes restless, without interrogating which kind. Mirrors R-07. | Metric compression | The afternoon's body is what the gauge says it is. Affect is a face on a slider. | `bevel/p-06.png` (`bevel-p06-1`); `finch/p-5.png` (`finch-p5-1`) |
| G-08 | 18:20 | Gym, watch on the wrist. Post-set, Bevel surfaces the coaching card: "Efficient Morning Workout! That 45-minute Indoor Walk… bringing your Strain to 38% and keeping you within your normal range." Strain ring reads "38%." Coaching sub-line: "It's smart to focus on active recovery, especially with your Cardio Status currently in Overtrain…" | Would have lifted the same weights with no watch on the wrist. Would have accepted that the work feels different on a different day. Mirrors R-08. | Repair-by-reoptimization | The workout is graded. The next workout is prescribed. | `bevel/p-08.png` (`bevel-p08-1`, `bevel-p08-2`, `bevel-p08-3`) |
| G-09 | 20:15 | Evening. Opal Focus Report sequence surfaces: "Your Screen Time is X.X% higher than you declared" · "22 / 23 / 24 years… looking down at your phone" · "Did you know — Opal members saved 19 years yesterday" · "Let's recap — 3 YEARS." Finch mood check-in arrives in parallel. None of it can represent that part of the screen time was a call with the mother in the next room. | Would have closed the wooden interior door quietly, registered the mother's voice, recorded none of it. Mirrors R-09. | Structural erasure of context | The evening reduces to a screen-time recap. The family conversation is not loggable. | `opal/p-3.png` (`opal-p3-3`, `opal-p3-4`, `opal-p3-5`, `opal-p3-6`); `finch/p-5.png` (`finch-p5-1`) |
| G-10 | 22:30 | Bedtime. Bevel prompts: "Optimize your wind down" / "Avoid impacting your sleep quality" / "Receive bedtime reminders." Journal logging records Sugar / Alcohol / Caffeine / Mood / Hydration with quantities. Finch shows "✓ 3 day streak!" with "Streak Repair — 1/2 ON HAND" and "Start 3 more adventures to earn a Repair." Opal difficulty selector pre-configures tomorrow's session. | Would have placed the folded thermal receipt next to a glass of water, left the unfilled Permit form on the table, slept when they slept. Mirrors R-10. | Conditional rest legitimation | Tomorrow's score is already being prepared. Today's last hour is staged as input. | `bevel/p-05.png` (`bevel-p05-1`, `bevel-p05-2`, `bevel-p05-3`); `bevel/p-03.png` (`bevel-p03-1`); `finch/p-7.png` (`finch-p7-1`, `finch-p7-2`, `finch-p7-3`); `opal/p-1.png` (`opal-p1-6`) |

### Notes on evidence handling
- The "X" placeholder in "X goals left for today!" and "X.X% higher than you declared" matches the verbatim string as inventoried in `highlight_inventory.md`; do not substitute a numeric value unless a specific captured screenshot displays one.
- The Opal "SCREEN TIME TODAY" label (G-03) is verbatim from `opal-p1-1`; do not invent a specific minutes value for the widget.
- The Bevel "afternoon dip" framing at G-07 uses the same "73%" readout cited at G-01; this is intentional — the same gauge cycles through the day. Do not invent an alternative copy line.
- No stage uses copy not already in `highlight_inventory.md`. If a designer is tempted to add flavour copy (motivational tagline, headline, slogan), do not. Leave the cell at the verbatim string above.

### Mechanism cycle across the day

Five clusters × two stages each, distributed to match the Refusenik diptych:

| Mechanism | Stages |
|---|---|
| Metric compression | G-01, G-07 |
| Target-gap visibility | G-02, G-05 |
| Structural erasure of context | G-03, G-09 |
| Repair-by-reoptimization | G-04, G-08 |
| Conditional rest legitimation | G-06, G-10 |

## 4. Visual layout instructions (Figma build)

### 4.1 Canvas and grid

- **Frame**: one Figma frame, A2 landscape, 594 × 420 mm. Bleed 3 mm. Safe area 12 mm from each edge. Page within the thesis Figma file (`Dz0RE2QkwilgPSBR20HV5l`) named `journey-map-governed`.
- **Grid**: 12 columns × 8 rows, gutter 6 mm, column width 46 mm. Use Figma layout-grid utility (not auto-layout) so stage columns align between the two maps when overlaid against light.
- **Stage columns**: stages G-01 to G-10 occupy columns 2–11. Column 1 reserved for lane labels (left margin). Column 12 reserved for the legend strip (right margin).
- **Lane rows**: four horizontal swimlanes, each 70 mm tall, stacked top to bottom in order A → B → C → D. A 30 mm header strip sits above; a 30 mm footer strip sits below.

### 4.2 Header strip (top 30 mm)

- Map title, top-left: *"A day, structured. Governed-subject journey."* Set in the thesis design system's H1 text style (verso variant).
- Time strip, centered: ten time stamps (07:10, 07:30, 08:50, 09:30, 11:45, 12:30, 14:00, 18:20, 20:15, 22:30) in the body-small text style. Each stamp is the column anchor. The time strip is identical to the Refusenik map's time strip.
- Diptych key, top-right: *"Verso. The recto of this spread carries the Refusenik counter-journey (R-01 to R-10) at the same time stamps."* Body-small.

### 4.3 Lanes

**Lane A — What the governed subject does** (top swimlane, 70 mm)

- Renders the action description and the verbatim system prompt from the stages table.
- Visual treatment: solid 1.5 pt rule beneath each stage cell in the *ink-primary* color token. Action text at 100% opacity, body style. Verbatim system prompts set in the design system's monospace text style at body-small size, distinguished from action text by the type style (not by colour). A small black square keypoint marker (4 × 4 mm) sits on the rule for each stage.
- Where a stage involves a captured screenshot, include a 28 × 28 mm cropped thumbnail of the highlighted region directly above the stage cell. Use the annotated PNGs in `screenshots/annotated/` where they exist. If a stage's touchpoint thumbnail is not yet annotated, place a placeholder rectangle at the same dimensions with the source file name in caption type.
- No device-frame chrome around the thumbnails (no rendered iPhone bezels, no Apple Watch shells). The thumbnail is the cropped UI rectangle only.

**Lane B — What they skip (Refusenik counterpart, faint trace)** (second swimlane, 70 mm)

- Renders the would-have-been Refusenik action from the stages table at the same time stamp.
- Visual treatment: this is the trace. Text set at *ink-primary* color token but 20% opacity. Connecting rule is a 0.25 pt hairline at 25% opacity, no markers. The trace must read as something the Refusenik day would have done at this time, sitting visibly underneath the governed day.
- **No positive valence**. The Lane B trace is the structural complement, not a moral alternative. Do not render the Refusenik action as more attractive, calmer, lit differently or visually idealized. The contrast between solid and trace is the diptych device; do not add a second contrast on top of it.
- No green tints, no halo, no asterisks, no commentary glyphs.

**Lane C — Mechanism activated** (third swimlane, 70 mm)

- Single token per stage drawn from the five-cluster vocabulary: *metric compression*, *target-gap visibility*, *repair-by-reoptimization*, *conditional rest legitimation*, *structural erasure of context*. Set verbatim. No paraphrase.
- Visual treatment: each token sits inside a 40 × 12 mm pill at 0% fill, 1 pt stroke in *ink-secondary*. Text set in caption text style, all caps (match Refusenik map).
- The five clusters are color-coded in the legend (column 12). Pill stroke picks up the cluster's accent token (*accent-1* through *accent-5*) at 100%. Token-to-accent assignment is fixed across both maps so the diptych legend reads as one key.
- On this map the pill stroke is solid 1 pt; on the Refusenik map the pill stroke is the same but the pill carries no fill on either side. The visual difference between *activated* and *withheld* is carried by the rest of the column (solid Lane A here, trace Lane A on the Refusenik), not by the pill itself.

**Lane D — Subject reading** (fourth swimlane, 70 mm)

- A short line of body-small italic text per stage describing what the governed subject registers: a guilt signal, a deficit reading, a target-gap verdict. Copy is the analyst-authored short lines in the stages table (e.g. *"The body's state is what the score says it is. Embodied sensation defers to the verdict."*).
- Visual treatment: small italic. No icon. No emoji. The lane is intentionally quiet so the eye returns to Lane A.

### 4.4 Footer strip (bottom 30 mm)

- **Left**: a single dense paragraph carrying the "What this map argues" passage (§6 below). Body text. No quote marks. No italics.
- **Center**: source legend keyed to the Source evidence column of the stages table. Three sources only: `screenshots/highlight_inventory.md`, `may22-master.md` §3.4.4 (mechanism definitions), `screenshots/factsheet_image_assignments.md` (composed factsheet PNGs).
- **Right**: five-cluster color legend (the §3.4.4 vocabulary). Each cluster name appears in caption style with a 6 × 6 mm filled swatch in its accent token. Order matches §3.4.4: metric compression, target-gap visibility, repair-by-reoptimization, conditional rest legitimation, structural erasure of context. Legend is identical to the Refusenik map's legend.

### 4.5 Type stack (thesis design system, file `Dz0RE2QkwilgPSBR20HV5l`)

Use existing text styles from the thesis Figma design system. Do not create new styles. Map as follows:
- Map title → H1 (verso variant)
- Time stamps → body-small
- Lane A action text → body
- Lane A verbatim system prompt → monospace body-small
- Lane B trace text → body, color override only (ink-primary @ 20%)
- Lane C tokens → caption, all caps
- Lane D subject-reading text → body-small italic
- Footer paragraph → body
- Legend labels → caption

If a referenced style does not exist in the current state of the file, fall back to the nearest documented style and log the mismatch as a backlog item rather than inventing a new style.

### 4.6 Color tokens

Use existing tokens from the design system's color collection. No new colors. Token map (identical to Refusenik map):
- *paper* — frame fill
- *ink-primary* — Lane A text, screenshot thumbnails, Lane A rule, Lane C pill stroke when no cluster accent is applied
- *ink-secondary* — lane labels, footer legend text
- *ink-primary @ 20% opacity* — Lane B trace text and hairline
- *accent-1* to *accent-5* — five mechanism clusters (assignment fixed in the legend; reused identically on the Refusenik map so the diptych legend reads as one key)

### 4.7 Stroke and opacity table (precise)

| Element | Weight | Color token | Opacity |
|---|---|---|---|
| Lane A stage rule | 1.5 pt | ink-primary | 100% |
| Lane A keypoint marker (square) | filled 4 × 4 mm | ink-primary | 100% |
| Lane A screenshot thumbnail border | 0.5 pt | ink-secondary | 100% |
| Lane B trace rule | 0.25 pt | ink-primary | 25% |
| Lane B trace text | n/a | ink-primary | 20% |
| Lane C pill stroke | 1 pt | accent-1 to accent-5 | 100% |
| Lane D italic text | n/a | ink-secondary | 100% |
| Diptych key text | n/a | ink-secondary | 100% |

### 4.8 Compliance-signal rule (binding)

The map signals compliance through density and accumulation. The following devices are forbidden anywhere in the frame: green checks of approval, gold stars, badge glyphs that are not screenshotted system UI, sparkles, fireworks, celebration confetti, "you did it" overlays, motivational typography (oversized headlines like *YOU GOT THIS*), self-affirming graphic decoration, photographs of athletes or wellness models, hand-lettered captions, watercolor textures.

The compliance reading is carried by (a) the cumulative density of screenshot thumbnails along Lane A across all ten stages, (b) Lane C's *activated* mechanism cycle and (c) the diptych pairing with the Refusenik map. Do not add a secondary visual celebration of the compliance loop; the loop's structural completeness is the visual claim.

## 5. The screenshot thumbnail strip — visual treatment

Lane A's thumbnails are the evidentiary backbone of this map. They are the visible counterpart to the Refusenik map's line drawings of physical objects (paper notebook, unfilled Permit form, NIL receipt). Where the Refusenik map shows the physical world the subject inhabits, this map shows the screen world. Treat them with the same care.

- Use cropped, highlighted PNGs from `screenshots/annotated/` per the factsheet image assignments. If a thumbnail crop is not yet produced for a specific bbox cited in the stages table, regenerate it via `screenshots/annotate.py` against `picks.json` rather than substituting an adjacent crop.
- Dimensions: 28 × 28 mm. Crops that are landscape or portrait by source are letterboxed within the 28 × 28 mm slot using *paper* fill, not white.
- Border: 0.5 pt hairline in *ink-secondary*. No drop shadow. No phone bezel. No tilted angle.
- Where a stage uses two thumbnails (G-03, G-05, G-06, G-07, G-09, G-10), stack them vertically within the slot at 28 × 13 mm each with a 2 mm gap. If three are required, reduce to 28 × 8 mm each with 2 mm gaps; do not exceed three thumbnails per stage.

The thumbnails are *not* the visual climax of the map. They are evidentiary anchors. If during build the thumbnails read as the spread's hero element, reduce their dimensions to 24 × 24 mm and lower their border opacity. The thumbnails sit at the same hierarchical level as the action text in Lane A.

## 6. What this map argues (≤150 words)

The day is structured by the five mechanisms of §3.4.4. The subject does not move between apps to satisfy distinct needs; the subject is handed forward between three apps that recycle the same compliance loop. Every legible touchpoint either compresses a state into a verdict, exposes a gap between conduct and target, channels the gap into a behavioural correction, conditions rest on instrumental justification or proceeds while the context that would explain deviation remains structurally invisible. Bevel, Opal and Finch occupy different repair currencies, but the recurrent affect they manage is the same: the gap between conduct and target. By 22:30 the day has not produced adequacy; it has produced a renewed deficit and a refreshed metric. The compliance loop's defining feature is that the next day begins already in deficit. This is the visual claim: the loop is not a flaw in the user experience. It is the experience.

## 7. Anti-goals

The build must not do any of the following. Each is a known failure mode.

- Do not show the subject as a victim, as helpless, or as duped. The subject is a competent, consenting governed agent; show evaluative position, not victimhood.
- Do not use emotion icons, face glyphs, mood emojis or sentiment gauges anywhere in the frame. Lane D is text only. (Where a *system UI* uses face icons — e.g. the Finch mood check-in — it appears only inside a captured screenshot thumbnail, never as a freestanding glyph.)
- Do not read this map as a "user flow" in the product-design sense. There are no decision diamonds, no success branches, no failure branches. Each stage already is the outcome.
- Do not propose any improved alternative, redesigned screen, or "better" copy. This is not a usability artefact.
- Do not paraphrase UI strings. Verbatim only. If the verbatim string is not in `screenshots/highlight_inventory.md`, leave the cell at `[EVIDENCE NEEDED]` and halt.
- Do not use product-optimization vocabulary anywhere on the canvas: *friction*, *delight*, *engagement*, *retention*, *smooth*, *seamless*, *frictionless*, *journey* as life-stage metaphor (the document title's "journey map" is the methodological term and is exempt), *ritual*, *mindful*, *intentional*, *gentle*. The only allowed instance of such language is inside Lane A when the app itself uses it (e.g. Opal's "fight back" or Finch's "self-care best friend").
- Do not invent mechanism vocabulary. Use the five §3.4.4 clusters verbatim. Do not coin a sixth.
- Do not include the Refusenik day's content in Lane A. Refusenik content appears in Lane B only, as faint trace text. The two maps remain structurally distinct halves of one diptych.
- Do not include any green checkmarks, gold stars, achievement badges, sparkle glyphs or motivational graphics. The compliance-signal rule (§4.8) is binding.
- Do not photograph the subject. The map is screenshot-thumbnail and typography only.
- Do not invent a slogan, a closing line, or a "summary takeaway" at the bottom-right. The footer carries the §6 paragraph and the legends only.

## 8. Build checklist for the designer

Complete when each item is checked:

1. A2 landscape frame placed in the thesis Figma file (`Dz0RE2QkwilgPSBR20HV5l`), verso page named `journey-map-governed`.
2. 12-column grid applied per §4.1.
3. Header strip with title, time stamps and diptych-key text placed per §4.2. Time stamps match the Refusenik map column for column.
4. Four horizontal swimlanes set up per §4.3, ordered A → B → C → D top to bottom, identical lane heights to the Refusenik map.
5. Ten stage columns populated from §3, using only the text in the stages table.
6. Lane A screenshot thumbnails sourced from `screenshots/annotated/` per the source evidence column. No invented thumbnails. If an annotated crop is missing for a cited bbox, regenerate via `screenshots/annotate.py` against `picks.json` before exporting.
7. Lane B trace text and 0.25 pt hairlines applied at the documented opacities. No positive-valence treatment of the Refusenik counterpart.
8. Lane C pills set with the verbatim five-cluster vocabulary, accent strokes assigned identically to the Refusenik map.
9. Lane D italics placed using only the analyst-authored copy in the stages table.
10. Footer paragraph carrying §6 verbatim, source legend and cluster legend placed per §4.4. Cluster legend is identical to the Refusenik map's legend.
11. Anti-goals (§7) reviewed against the final frame before export. If any item from §7 is present, remove before export.
12. Diptych cross-reference check: ten rows G-01 to G-10 align in time stamp to ten rows R-01 to R-10 on the Refusenik map. If discrepancies appear, the Refusenik spec is the authoritative anchor; this spec conforms to it.

## 9. Provenance index

Every copy citation in Lane A and every screenshot thumbnail traces to one of:

- `screenshots/highlight_inventory.md` — verbatim UI copy strings, with bbox IDs (`bevel-pXX-N`, `opal-pXX-N`, `finch-pXX-N`).
- `screenshots/factsheet_image_assignments.md` — composed factsheet PNGs in `screenshots/annotated/`.
- `screenshots/picks.json` — bbox coordinates feeding `annotate.py`.
- `writings/may22-master.md` §3.4.4 — mechanism definitions, used verbatim in Lane C tokens and legend.

No prop, copy line or thumbnail on the map may exceed this provenance list. If a build decision requires an unanchored element, halt and return to the user.

## 10. Diptych pairing reference (cross-check with Refusenik spec)

| Time | G-XX (this map) — mechanism activated | R-XX (Refusenik map) — mechanism withheld |
|---|---|---|
| 07:10 | G-01 — Metric compression | R-01 — Metric compression |
| 07:30 | G-02 — Target-gap visibility | R-02 — Target-gap visibility |
| 08:50 | G-03 — Structural erasure of context | R-03 — Structural erasure of context |
| 09:30 | G-04 — Repair-by-reoptimization | R-04 — Repair-by-reoptimization |
| 11:45 | G-05 — Target-gap visibility | R-05 — Target-gap visibility |
| 12:30 | G-06 — Conditional rest legitimation | R-06 — Conditional rest legitimation |
| 14:00 | G-07 — Metric compression | R-07 — Metric compression |
| 18:20 | G-08 — Repair-by-reoptimization | R-08 — Repair-by-reoptimization |
| 20:15 | G-09 — Structural erasure of context | R-09 — Structural erasure of context |
| 22:30 | G-10 — Conditional rest legitimation | R-10 — Conditional rest legitimation |

This pairing table is the structural seam between the two specs. If either spec changes the time stamp or the mechanism for a given row ID, the other spec must be updated to match. The Refusenik spec is the canonical anchor; modifications start there and propagate here.
