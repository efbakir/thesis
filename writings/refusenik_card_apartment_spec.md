---
title: Refusenik membership card and apartment installation — production spec
purpose: Hand-off spec for the two remaining Refusenik visual assets that populate Figure 4.2 in §4.4.4. The card is built from scratch on this document. The apartment is staged or rendered from this document. No prose for §4.4 is drafted here.
target deliverable: (A) one ID-1 card, two sides, print-ready PDF plus physical mock; (B) one still image of the apartment installation, photographic or rendered, 300dpi.
turnaround: >-
  8 to 10 focused hours at medium fidelity (Part A: 3 to 4 hours,
  Part B: 5 to 6 hours).
anchors: may22-master.md §4.4.1, §4.4.3; chapter4_refusenik.md; artifact_nil_brand_spec.md; artifact_permit_form_spec.md; artifact_permit_form_scenarios.md.
register: information
register_rationale: >
  The card (Part A) carries text declarations (REST IS NOT RECOVERY, This card
  is carried, not used, Already enough) that the reader has to read and weigh
  against the empty zones (no name, no signature, no serial). The reading is
  what produces the critical effect. The apartment still (Part B) sits in the
  art register; the file is therefore mixed-register and is logged under both
  registers in the index.
---

# Decisions locked (2026-05-26)

The three open decisions in the original spec are now resolved. The recommendations below are merged into A.3, A.4, and B.5 in this revision.

1. **Card front, secondary line:** **leave blank**. The empty bottom-right zone reads louder than any line and refuses the name-slot register.
2. **Card back, line 3:** **"This card is carried, not used."** Authorised as carrier-not-user distinction central to §4.4.1. Not in pre-existing source. Originates with this spec and is locked here as the canonical Refusenik card line.
3. **Card back, line 4:** **"Already enough."** Sourced from the documentary end title quoted in §4.6.1 ("NIL. Already enough.").
4. **Apartment still production tier:** **medium** (phone capture in the user's actual apartment, 5 to 6 hours, see B.5).

The detailed sections below carry the locked decisions in line.


# Part A — The Refusenik membership card

The card has one function: to be carried. It is not scanned, paired, redeemed, or shown at a door. Per §4.4.1, "a membership card does nothing functionally; carrying it is the rite." This spec keeps the object inert by design. Every visual decision restricts what the card can do.

## A.1 Format and material

| Spec | Value | Source |
|---|---|---|
| Format | ID-1, 85.6 × 53.98 mm, rounded corners r = 3.18 mm | ISO/IEC 7810 |
| Thickness | 0.76 mm (standard credit-card stock) | ISO/IEC 7810 |
| Substrate | PVC card with soft-touch matte black coating, both sides | User direction in prompt 04 |
| Print process | Single white silkscreen or thermal foil on black; no offset, no four-colour | Constraint of the substrate, holds the austere register |
| Edge | Cut edge, no bevel, no metallic foil | Refuses badge register (see Anti-goals) |
| Surface variant | None: no embossing, no debossing, no spot UV | Embossing reads as credit-card or club tier (see Anti-goals) |

The matte black soft-touch finish is the same finish used on Bevel hardware. This choice is deliberate and inverts the NIL palette (warm white #F8F4ED, soot black #1A1A18). The card sits in the same designed world as NIL but signals the persona register rather than the brand register through chromatic inversion. The card is not a NIL product; it is the object carried by the figure that the NIL world is built around.

## A.2 Type stack

The card uses the **NIL type system**, inverted to white on black. Rationale: §4.4.3 establishes that "the Refusenik and NIL are not alternatives" but two rhetorical registers of one designed world. Using a distinct type system would split the ecosystem visually. Inverting the chromatic register inside the same typography signals continuity at the system level and difference at the register level.

| Element | Type | Size | Source |
|---|---|---|---|
| Primary copy (front) | Helvetica Neue Light, letterspacing +200, all caps | 11 pt | artifact_nil_brand_spec.md §3 |
| Secondary copy (front) | Helvetica Neue Light | 7 pt | artifact_nil_brand_spec.md §3 |
| Back body text | Helvetica Neue Regular | 7 pt, 9 pt leading | artifact_nil_brand_spec.md §3 |
| Italic emphasis | Garamond Premier Pro Italic | 7 pt, rare, only on the word the card refuses to claim | artifact_nil_brand_spec.md §3 |

No bold weights anywhere. No drop caps. Numbers, if any, are spelled out (artifact_nil_brand_spec.md §6, voice axiom 9). No contractions in canonical copy (chapter4_nil_brand.md line 134).

Ink: warm white (#F8F4ED) on soot black (#1A1A18). The ink is the same warm white that is the NIL background, which lets the card read as the inside-out of a NIL surface rather than as a separate object.

## A.3 Front design

### A.3.1 Layout

```
┌──────────────────────────────────────────────┐
│                                              │
│                                              │
│                                              │
│   REST IS NOT RECOVERY                       │
│                                              │
│                                              │
│                                              │
│                                              │
│                                              │
│                                              │
│                                              │
└──────────────────────────────────────────────┘
```

One text zone. Left-aligned baseline at the optical centre of the card. The bottom-right zone is empty by decision (see Decisions locked, decision 1).

### A.3.2 Copy

**Primary line (centre, 11 pt Helvetica Neue Light, +200, all caps):**

> REST IS NOT RECOVERY

Character count: 21 including spaces. Source: may22-master.md §4.4.1, figure caption naming this as the canonical Refusenik public-space poster text: "a public-space poster ('REST IS NOT RECOVERY')". The card recycles the poster line because the ecosystem (§4.4.3) explicitly allows public-space objects to migrate between registers. The line travels from the poster (public surface) onto the card (carried surface) without changing the artifact world.

**Secondary line (bottom-right):**

**Locked: no secondary line.** The bottom-right zone is left empty. The empty zone reads as the field a credentialing card would fill, deliberately unfilled. The blank is the second visual decision on the front, after the absence of an issuer mark in the bottom-left corner. Together the two empty corners frame the single primary line at the optical centre.

### A.3.3 Mark treatment

No logo, no logomark, no sigil, no monogram. §4.4.1 does not assign the Refusenik a logo, and the spec note that "the card does nothing functionally" extends to the front face: a logomark would assign the card the function of brand carrier. The absence of a mark is the mark.

The bottom-left corner, where credit cards carry an issuer logo, holds nothing. The negative space is the visual decision.

### A.3.4 Hierarchy

The eye reads, in order:
1. **REST IS NOT RECOVERY** (primary line, centre). The line is the position the card announces.
2. The empty bottom-left corner (absent issuer mark). The viewer registers that nothing is there.
3. The empty bottom-right corner (absent identifier slot). The viewer registers that nothing is there either.

The card does not lead with an identifier. It leads with a position. This inverts the hierarchy of every credentialing card the format references.

## A.4 Back design

### A.4.1 Layout

```
┌──────────────────────────────────────────────┐
│                                              │
│   NIL is not a wellness product.             │
│   NIL is a position.                         │
│                                              │
│   This card is carried, not used.            │
│   Already enough.                            │
│                                              │
│                                              │
│                                              │
│                                              │
└──────────────────────────────────────────────┘
```

Single text block, top-left. Margins: 6 mm top, 6 mm left. Block runs to a maximum width of 65 mm and a maximum height of 25 mm. No terms-and-conditions register. No serial number. No barcode. No magstripe (the substrate carries none). No signature panel.

### A.4.2 Copy

The back is the moment to register the refusal in text. Membership cards conventionally hold terms on the back. This card holds a position instead. The text block is small, austere, and inverts the legal-disclaimer genre by stating what the card does not do.

**Locked copy (four lines, two stanzas, 7 pt Helvetica Neue Regular, 9 pt leading, one blank line between stanzas):**

> NIL is not a wellness product.
> NIL is a position.
>
> This card is carried, not used.
> Already enough.

Sources:
- Lines 1 to 2: artifact_nil_brand_spec.md §9 (NIL Box back-of-label: "NIL is not a wellness product; NIL is a position."), split across two lines per the card's typographic block.
- Line 3: "This card is carried, not used." Authorised by the user on 2026-05-26. Not in pre-existing source; originates with this spec to anchor the carrier-not-user distinction central to §4.4.1 ("carrying it is the rite"). This is the canonical Refusenik card line going forward and may be cited in §4.4.4 as such.
- Line 4: "Already enough." Sourced from the documentary end title quoted in §4.6.1 ("NIL. Already enough."), trimmed of the brand prefix because the brand prefix is already supplied by lines 1 to 2.

No italic emphasis. Italic is reserved in the NIL system for product nouns held at arm's length (artifact_nil_brand_spec.md §6, voice axiom 8); none of the four lines is a product noun.

### A.4.3 Mark treatment

No mark on the back. No issuer block, no Visa-style hologram, no "this card is the property of" disclaimer. The lower two-thirds of the back are empty. The emptiness is the second register of the refusal: the card does not need to disclose ownership, jurisdiction, or expiry because it does not function.

### A.4.4 Hierarchy

The eye reads, in order:
1. Line 1 of the text block ("NIL is not a wellness product."). The reader is told what the card is not before being told anything else.
2. Line 2 ("NIL is a position."). The reader is told what the brand world the card belongs to does instead.
3. Line 3 ("This card is carried, not used."). The reader is told what the carrier does with the object.
4. Line 4 ("Already enough."). The reader is told the position the card closes on.
5. The empty lower two-thirds. The reader registers that no terms apply.

## A.5 Critical anchor

The card refuses, in a single object, the three §3.4.4 mechanisms that §4.4.1 names as the Refusenik ecosystem's primary refusals. It refuses **metric compression** by carrying no number: no member ID, no points, no tier. It refuses **structural erasure of context** by withholding the data fields that a real card would render legible (name, status, expiry, residency); the carrier is not made into a recordable subject by the object. It refuses **repair-by-reoptimization** by being inert: the card is not handed to anyone to fix anything, does not prescribe a corrective action, and routes no failure into renewed compliance. The card carries one line on the front and one block on the back, both of which state a position rather than a fact about the holder. The card is small. The refusal is exact: it converts the form of a credential into the form of a carried position, without crossing into badge, club, or app-pairing registers.

Word count: 153.

## A.6 Anti-goals

- **No badge or accreditation register.** No laurel wreaths, no embossed seals, no chevrons, no "certified" copy, no signature-of-issuer block. The card refuses the institutional register that the Permit form (artifact_permit_form_spec.md) deliberately occupies; the two artifacts split the register on purpose.
- **No club register.** No "member since," no tier indicator, no founder series numbering, no edition count. The card admits no one to anything.
- **No app pairing or digital function.** No QR code, no NFC chip, no URL on either face, no "scan to activate" copy, no companion-app reference. The substrate carries no digital trace by spec.
- **No NIL logotype on the card.** The card lives in the NIL visual system through type and chromatic inversion, not through logo carriage. A NIL logo on the card would turn the persona register into a brand merchandise object.
- **No name slot, no signature panel, no expiry.** The card is unfilled by design and remains unfilled in production. There is no field to complete.

## A.7 Production checklist

- [ ] Set up ID-1 artboard in Figma, 85.6 × 53.98 mm, 3 mm bleed, corner radius 3.18 mm
- [ ] Load Helvetica Neue Light and Regular, Garamond Premier Pro Italic
- [ ] Compose the front per A.3.1, bottom-right zone empty (decision locked)
- [ ] Compose the back per A.4.1 with the four-line locked copy in A.4.2
- [ ] Export print-ready PDF, 300 dpi, CMYK with one spot white channel for the silkscreen pass
- [ ] Send to a card printer that handles soft-touch matte black PVC with white silkscreen (Moo's Luxe range, or any Italian local printer that produces hotel keycards). Order quantity: 50 minimum on most lines.
- [ ] Save the source file alongside as `refusenik-card-source.fig` in `writings/images/`
- [ ] Photograph one finished card on warm white linen for the §4.4.4 figure, matching the NIL Envelope flat-lay grammar (artifact_nil_brand_spec.md §11)

# Part B — Apartment installation, one render brief

This brief produces one still image. The still is tile (ii) of Figure 4.2 per §4.4.1's figure caption: "a photograph of the apartment installation (analog clock, paper journal, no smartwatch)." The brief stages the corner of the apartment described in §4.4.1 and the absorbed prop logic established in §4.4.3.

## B.1 Shot description

**Corner of the apartment:** the kitchen table, seen from the seated position of the table's user. The table is the §4.4.1 anchor for the absorbed permit form: "an unfilled 'Application for Daily Rest Permit' on the kitchen table among utility bills and ordinary mail." The kitchen table is the load-bearing surface of the installation. No other corner of the apartment carries the same anchoring function.

**Time of day:** late morning to early afternoon, approximately 11:00 to 13:00. The window light is high enough to be ambient rather than directional. The light reads as daylight, not as styled golden hour. Per §4.4.1, the Refusenik's life "explicitly includes illness, fatigue, slow days and unmeasured time as ordinary content"; the time of day shown is an ordinary time, not a moment that demands explanation.

**Lighting register:** ambient daylight from a single window, off-frame to the upper left. No artificial fill. No bounce card. No reflector. The light arrives the way it would arrive in a real apartment in a Mediterranean European city in 2030. Warm tones come from the wall surfaces, not from a colour grade.

The grammar borrowed is the **documentary register** described in the storyboard genre references: slow grammar, warm tones, ambient retail-design photography. The lighting matches the documentary's grammar but holds the still photograph at one degree of remove from the Aesop campaign register: the photograph is closer to a domestic interior than to a brand surface.

## B.2 Prop inventory

All props anchored to source. Numbering reads left to right, then top to bottom in the frame.

| # | Prop | Position in frame | Scale | Visibility | Source |
|---|---|---|---|---|---|
| 1 | **Analog clock**, wall-mounted, plain face, second hand visible | Upper background, off-centre, partially cut by the top of the frame | Occupies approx. 8 percent of frame area; legible enough that the hands can be read | Wall, behind the table | may22-master.md §4.4.1 |
| 2 | **Paper journal**, A5 or smaller, closed, well-used cover, no brand visible | Mid-left of the table surface | Occupies approx. 10 percent of frame area | Closed and pushed slightly away from the table edge | may22-master.md §4.4.1; chapter4_refusenik.md §5 |
| 3 | **Hand-written daily notes that do not include goal lists** | One sheet of plain paper, ruled or unruled, partially under the journal | Half-visible, half-covered | The visible portion shows running prose or short observations, not a vertical column of checkable items | may22-master.md §4.4.1 |
| 4 | **Unfilled "Application for Daily Rest Permit"** (Mod. PQR-26/A, blank fourth variant of the master form) | Mid-right of the table, oriented landscape-rotated so the header reads from the camera's angle | Occupies approx. 18 percent of frame area; the seal and form code are legible at print size | Top sheet of a small stack of paper, no stamp, no ink, no signature | artifact_permit_form_spec.md §8 ("a fourth, blank version of the master form"); may22-master.md §4.4.1, §4.4.3 |
| 5 | **Utility bills** (one or two), in their original envelopes, postmarks visible | Lower right of the table, partially under the permit form | Occupies approx. 6 percent of frame area | One envelope opened, the other closed | may22-master.md §4.4.1, §4.4.3 |
| 6 | **Ordinary mail**, one or two pieces: a flyer, a postcard, or a window envelope from a non-utility sender | Lower left of the table, slightly off the front edge | Occupies approx. 4 percent of frame area | One piece is upside-down relative to the camera, the way real mail accumulates | may22-master.md §4.4.1 ("among utility bills and ordinary mail"), §4.4.3 |

**Notes on arrangement.** The permit form is the visual anchor of the still. It must read as the largest single object on the table, but it must not be staged as the subject of the photograph. Its scale and position make it visible; the surrounding clutter prevents it from reading as a centrepiece. Per §4.4.3, the form is "staged as ordinary household paperwork rather than as bureaucratic spectacle." The other mail is what does that staging.

The journal and the notes are mid-left, the form and the bills are mid-right. The diagonal across the table from upper-left (journal) to lower-right (bills) carries the eye across the unfilled form in the middle. The clock anchors the upper field.

## B.3 What is deliberately absent

The absence is part of the photograph's argument. The frame must contain none of the following.

- **Wearables of any kind.** No smartwatch on the wrist of a hand in frame, no fitness band on the table, no Oura ring, no Whoop strap, no Bevel device. Per §4.4.1.
- **Smartphones.** No phone on the table, no phone face-down, no phone visible in any pocket of a chair, no phone charger cable, no charging dock.
- **Dashboards or screens.** No laptop, no tablet, no e-reader, no monitor in the background. No screen of any kind in or behind the frame.
- **Fitness equipment.** No dumbbells, no resistance bands, no foam roller. The Refusenik lifts in a gym (chapter4_refusenik.md §4 threshold 4), not in the apartment.
- **Planner with goal columns.** No bullet journal page with habit-tracker grids, no weekly-spread with crossed-off tasks, no Notion printout, no daily-quantification artefact. The hand-written notes (prop #3) must not slip into this register.
- **Calendars with marked targets.** No wall calendar with circled dates, no Productivity-Method scheduling boards.
- **App packaging, app stickers, app merch.** No Bevel box, no Opal-branded surface, no Finch plush.
- **Wellness signifiers in the visual sense.** No essential-oil diffuser, no yoga mat, no meditation cushion, no incense burner. The Refusenik is not a wellness consumer who has switched products; they have refused the deficit model that organises the category.
- **The NIL receipt.** The thermal-printed receipt referenced in chapter4_refusenik.md §5 is a separate artifact (the NIL machine output) and belongs in a separate figure. Keeping it out of this frame preserves the apartment-as-domestic register; the receipt is the persona-meets-brand object and lives in tile (i) or in a separate still, not here.

The absences read against the presence of the bills and the form. The argument the photograph makes is not that the Refusenik has emptied a room, but that this domestic surface contains the apparatus of contemporary governance (utility bills, the state's rest-petition form) and refuses one specific object class (the optimisation devices).

## B.4 Composition notes

- **Camera angle:** approximately 30 to 45 degrees from horizontal, looking down at the table from the seated user's eye height. Not overhead (overhead flat-lay reads as wellness Instagram). Not at table-height (which reads as cinematic still and over-stylises). The angle matches the angle at which a person seated at the table would actually see the table.
- **Lens equivalent:** 35 mm to 50 mm full-frame. Avoid wide angles (28 mm and below) which distort the rectangularity of the form and add lifestyle-photography spectacle. Avoid tight portrait lenses (85 mm and above) which produce too much bokeh.
- **Depth of field:** moderate. The permit form, the bills, and the journal are all in focus. The clock in the background may fall into mild softness but its hands must remain readable. No shallow-DOF bokeh; that register sits inside Aesop campaign photography rather than inside documentary stillness.
- **Framing:** the table fills the frame edge to edge, with the table's far edge visible and the wall above it carrying the clock. The near edge of the table runs off the bottom of the frame. Objects (the journal, the mail) extend off the frame edges; nothing is centred and contained as if for product photography.
- **Reference images** (mood-board, not to copy):
  - Saul Leiter's domestic interiors (warmth, ordinary surfaces, off-centre composition)
  - Sally Mann's *Family Pictures* apartment work (ambient daylight, lived-in surface texture)
  - *Le Quotidien* register (daily life as register, not as styled subject)
- **Reference register explicitly avoided:** Aesop campaign photography, Kinfolk flat-lays, MUJI Japan-house interiors. These belong to the NIL register (artifact_nil_brand_spec.md §2). The Refusenik documentary register sits one degree of remove from them. Visual cue for the difference: presence of paid bills and unanswered mail on the surface, not styled emptiness.

## B.5 Production options ladder

| Tier | Method | Estimated hours | Physical props to prepare |
|---|---|---|---|
| **High** | Physical staging in the user's actual apartment, photographed with a DSLR or mirrorless body (24 to 35 mm equivalent), tripod, no flash, ambient window light | 8 to 10 hours total: 2 to 3 for prop preparation (form printout, mail set, journal sourcing), 2 to 3 for staging, 1 to 2 for shooting, 2 for post-processing and selection | Print one blank Mod. PQR-26/A on A4 plain paper, 80 g/m² (artifact_permit_form_spec.md, master template, fourth variant); source one A5 paper journal; print or pull two utility envelopes from real mail (electricity, water, condominium); write one A4 sheet of running prose by hand; mount one analog clock on a clear wall section |
| **Medium** | Physical staging in the user's actual apartment, photographed on a phone (a modern phone with manual exposure control), no tripod required, ambient window light | 5 to 6 hours total: 2 for prop preparation, 1 to 2 for staging, 1 for shooting (more frames to compensate for the smaller sensor), 1 for post-processing | Same as high tier, except the lighting tolerance is wider because the phone's computational pipeline does some of the work |
| **Low** | Digital render in Figma (2D paste-up of photographic textures of each prop) or Blender (full 3D scene with PBR materials), composited with photographic source textures for the form, the bills, and the wood grain | 6 to 8 hours total: 2 to 3 for sourcing or shooting individual texture plates (form scan, envelope scans, wood grain photograph), 3 to 4 for composition and layering, 1 for grading | No physical staging required; the form and the envelopes must still be designed (the form already exists per artifact_permit_form_spec.md). Risk: the low tier reads as styled rather than documentary unless texture sourcing is rigorous |

**Locked: medium tier.** Phone capture in the user's actual apartment, 5 to 6 hours total. The medium-fidelity phone capture carries the documentary register more reliably than a render and fits the one-working-day budget. The DSLR option is dropped unless the user already has access to a body; renting one for this single still is disproportionate.

## B.6 Critical anchor

The photograph withholds, in a single frame, the three §3.4.4 mechanisms that §4.4.1 names as the Refusenik ecosystem's primary refusals. It withholds **metric compression** by including no device, no dashboard, and no number; nothing on the table reduces a state to a single value. It withholds **structural erasure of context** through the visible presence of the unfilled permit form: the form's printed fields for illness, caregiving and precarity sit among bills and ordinary mail, and per §4.4.3 the non-participation reads as ongoing refusal of the deficit model rather than as exit from it. It withholds **repair-by-reoptimization** by the absence of any object that proposes a corrective action; nothing on the table is positioned as deficient, so nothing on the table is positioned as needing repair.

Word count: 140.

## B.7 Anti-goals

- **No wellness-brand minimalism.** No Scandinavian beige walls, no marble countertop, no single bud vase, no white wall with one trailing plant, no styled emptiness. The apartment is in a city, in 2030, in an ordinary residential building. The surfaces are warm but not curated.
- **No virtue staging.** No clean desk, no perfectly aligned objects, no neat stack of bills sorted by date. The table is a working surface in mid-use, not a flat-lay. Per §4.4.1, the Refusenik must read as "Han's burnout subject still inside contemporary life, not as a Walden exception that has somehow escaped it."
- **No theatrical absence.** The absences listed in B.3 are not staged as visible voids. The argument is not "look at the empty wall where a device would be." The argument is the presence of the bills and the form alongside the absence of the devices. Domestic clutter does the work, not theatre.
- **No romantic register.** No candle, no journal opened to a poetic line, no coffee cup steaming in a backlit halo. The Refusenik is not a contemplative figure; they are someone whose life is not legible to a dashboard. The photograph must hold that ordinariness.

## B.8 Production checklist

- [ ] Print blank Mod. PQR-26/A from the master template (artifact_permit_form_spec.md), single A4 sheet, 80 g/m² plain paper, no marca da bollo stamp, no RESPINTA overprint
- [ ] Pull two real utility envelopes (electricity or gas, water, condominium) and one piece of ordinary mail (flyer, postcard, non-utility window envelope) from the user's actual mail
- [ ] Source or use an existing A5 paper journal, used cover, no visible brand
- [ ] Hand-write one A4 sheet of running prose: ordinary day observations, not a goal list, not a habit tracker. Voice rules per chapter4_refusenik.md §3
- [ ] Mount or use an existing analog clock on a clear wall section behind the table
- [ ] Arrange the table per B.2 prop inventory
- [ ] Wait for the window light to arrive between 11:00 and 13:00; do not use artificial fill
- [ ] Shoot at 30 to 45 degrees from horizontal, 35 to 50 mm equivalent, moderate DOF (per B.4)
- [ ] Take 15 to 30 frames with minor adjustments to prop position between frames; select one
- [ ] Post-process: hold the warm tones, do not raise saturation, do not add film grain, do not crop into a square (the rectangular crop preserves the documentary register)
- [ ] Export at 300 dpi for the thesis print figure; save the source RAW or HEIC alongside
- [ ] File the still as `refusenik-apartment-still-v1.[jpg|png]` in `writings/images/`

## B.9 Risk register

- **Risk: the form reads as the subject of the photograph.** Mitigation: scale (the form is 18 percent of the frame, not 50 percent); positioning (mid-right, not centred); and surrounding clutter (the bills and the mail visually contain it).
- **Risk: the absence of devices reads as theatrical.** Mitigation: include enough ordinary clutter that the absence is not the visible feature. The bills and the unanswered mail do the work.
- **Risk: the photograph drifts into Aesop register.** Mitigation: do not bring in styled props (no linen napkin, no ceramic mug, no minimalist water carafe); shoot at the user's actual table, not on a styled surface.
- **Risk: the apartment reads as a Walden exception.** Mitigation: per §4.4.1 and §4.4.3, the unfilled state form anchors the figure inside contemporary governance. The form must be present and legible enough that the institutional register registers.
- **Risk: the Italian-state form looks foreign in a non-Italian apartment.** Mitigation: the form is bilingual by spec (artifact_permit_form_spec.md §1), and the user's apartment, per the character document, is in a provincial Turkish town (chapter4_refusenik.md §2). If the still is shot in Milan, the geographic register is consistent. If the still is shot in Turkey, the bilingual English-on-Italian form is legible because the form's English petitioner-facing layer carries the address.

# Cross-asset notes

Both assets sit in the same designed world as NIL but occupy the persona register described in §4.4.1. The card belongs in the carrier's pocket; the apartment is the carrier's table. Together with the documentary tile (i) and the public-space poster tile (iv), they fill out Figure 4.2 per the §4.4.1 figure caption. Neither asset duplicates the work of the NIL brand sheet (artifact_nil_brand_spec.md), the documentary storyboard, or the permit triptych (artifact_permit_form_spec.md, _scenarios.md). The two assets specified here complete the Figure 4.2 budget without expanding the artifact set.

Hard constraints from prompt 04 hold throughout:

- All card copy is now sourced or user-authorised. The front carries REST IS NOT RECOVERY (§4.4.1 figure caption). The back carries the two-line NIL refusal block (artifact_nil_brand_spec.md §9), the user-authorised carrier-not-user line ("This card is carried, not used.", locked 2026-05-26), and the trimmed documentary end title ("Already enough.", §4.5.6).
- No new props. The apartment still uses only objects named in §4.4.1 and §4.4.3.
- No prose for §4.4. This is a production brief.
- No romantic register. The card is a carried object inside a designed world; the apartment is a table inside a city in 2030.
