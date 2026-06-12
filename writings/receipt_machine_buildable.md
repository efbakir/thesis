---
title: Receipt machine one-spread, buildable mock
purpose: >-
  Convert chapter4_receipt_machine.md into a single A3 landscape spread that a
  designer can build in Figma in 4–6 hours. The spread documents the Adequacy
  Receipt Machine as the third NIL artifact: hardware mock of the kiosk,
  printed receipt samples, an interaction diagram, and the receipt typography
  specimen. Layout document only. Brand voice and copy are not re-authored
  here; everything traces to the receipt machine spec by section number, with
  brand-voice provenance from chapter4_nil_brand.md §6 and
  artifact_nil_brand_spec.md.
source of truth: writings/chapter4_receipt_machine.md (primary), writings/chapter4_nil_brand.md §6 (brand-side rationale), writings/artifact_nil_brand_spec.md (typography, palette, voice axioms)
deliverable: one A3 landscape page, 300dpi PDF + 72dpi PNG, saved as receipt-machine-sheet-v1.pdf in writings/images/
turnaround: 4 hours (cuts applied) to 6 hours (full build)
register: information
register_rationale: >
  The A3 spread documents the Adequacy Receipt Machine through a hardware mock,
  two receipt samples, an interaction diagram, and a typography specimen. The
  spread carries an argument about the kiosk and requires reading the receipt
  copy, the interaction labels (PRESS, WAIT, RECEIVE), and the serial and bylaw
  conventions. The kiosk that the spread documents is itself functional, and
  the printed single-line receipts read in the art register; the spread is
  therefore mixed-register and is logged under all three registers in the index.
---

# Receipt machine one-spread, buildable mock

## 1. Canvas and what is being built

A3 landscape, 420 × 297 mm. Margins 15 mm all sides; live area 390 × 267 mm. Twelve-column grid, 5 mm gutter, column width 27.083 mm. Baseline grid 4 mm. The spread shows the Adequacy Receipt Machine as one artifact-page composed of four functional elements: a hardware mock of the kiosk (printer plus button on the documentary surface, per receipt machine spec §3), one or more sample printed receipts at 1:1 scale (per receipt machine spec §1), a small interaction diagram of the one-button issuance flow, and a typography specimen of the receipt itself. The kiosk has no screen; the screen-state row in §2 below is therefore marked N/A.

The grid matches the NIL spread (nil_spread_buildable.md §1) so the two artifact-pages read as a single visual system when the printed thesis presents them on facing spreads or in sequence. The variable collection from the thesis Figma file Dz0RE2QkwilgPSBR20HV5l is not reused; a sister collection is rebuilt for the brand artifact set, identical to the one declared in nil_spread_buildable.md §5 step 2.

## 2. Element placement plan

The spread is organised as three horizontal bands (top: identity and caption, middle: hardware mock and interaction diagram, bottom: receipt samples and brand sign-off) plus a footer. Coordinates are mm from the top-left corner of the A3 page.

| # | Zone | Content | Source in chapter4_receipt_machine.md | Coordinates (mm, x / y) | Type spec | Notes |
|---|------|---------|---|---|---|---|
| 1 | Caption strip | One line naming what this artifact does, in critical-design voice | [USER ACTION] | x: 15-405, y: 15-25 | Helvetica Neue Light 8 pt, +50 tracking, soot black, left-aligned | Sits above the identity row. Names the receipt machine without using the words receipt, machine, kiosk, or thesis. [USER ACTION: write this line in NIL voice or leave blank.] |
| 2 | NIL logotype lockup | `NIL` plus secondary line `The Adequacy Receipt` | §1 (receipt header `NIL`), §6 brand spec §6 (product name) | x: 15-195, y: 30-75 | Logotype: Helvetica Neue Light, 90 pt, letterspacing +200, soot black. Subline: Helvetica Neue Light, 12 pt, +200 tracking, soot black, 18 mm under logotype | Same component built in nil_spread_buildable.md §5 step 4. Reuse if available. |
| 3 | Hardware mock of the kiosk | Photograph or render of the thermal printer plus mechanical button on the documentary surface, with NIL signage above | §3 (materials list, setup configuration) | x: 205-405, y: 30-130 | n/a (raster image) | Reproduce the §3 form factor exactly: 80mm thermal printer on flat surface; single physical button next to printer; small `ISSUE` card above the button; small `NIL` card next to the printer; A3-or-larger NIL signage on white card stock mounted above. Do not invent housing, materials, or finish not in §3. Optional walnut or oak plate per §3 materials list. |
| 4 | Interaction diagram | A three-step diagram: one user (silhouette), one button (filled square), one output (receipt rectangle), connected by two arrows | §3 (capturing the interaction), §2 (state 2 issuance flow) | x: 15-195, y: 85-160 | Diagram strokes 0.5 pt soot black; arrows 0.5 pt soot black; step labels Helvetica Neue Light 7 pt, +50 tracking, all caps, soot black | Three label slots: `PRESS`, `WAIT`, `RECEIVE`. The `WAIT` label sits under the arrow between button and receipt to mark the 1.2 second delay declared in §2 (web spec) and reproduced at the kiosk per §3 (the wait is part of ritual integrity per §5 principle 2). Diagram is flat vector, no isometric perspective, no shadow. |
| 5 | Receipt sample, primary | 1:1 render of one printed receipt with the canonical copy variant | §1 (layout, typography, serial format, copy variants) | x: 15-95, y: 170-290 | Render at 80 × 120 mm, the §1 declared dimensions. Receipt typography per §1 (serif, single column, centred). | Use copy variant 1 ("You have already done enough today.") per §7 decisions. Serial: `2026-05-A-00471` (canonical example from §1). Bylaw reference: §3.2 (canonical example). |
| 6 | Receipt sample, secondary | 1:1 render of a second printed receipt with a different copy variant and a different bylaw reference | §1 (copy variants, bylaw variants) | x: 105-185, y: 170-290 | Render at 80 × 120 mm, same typography as Zone 5. | Use copy variant 8 ("This is the only confirmation that will be issued.") per §1 recommendation. Serial: must be different from Zone 5; generate a randomised five-digit suffix per §1 serial format. Bylaw reference: §7 (a different §1 variant). |
| 7 | Receipt typography specimen | The receipt content extracted at larger scale to show the typographic hierarchy of the receipt itself, including the single line of second-person address | §1 (layout, typography), §6 brand spec §6 (receipt is the only NIL surface using second-person address) | x: 200-330, y: 170-290 | Serif body per §1 (Cormorant or Source Serif at 11 pt body, 18 pt for the central sentence). Centred. | Render the four-block vertical hierarchy from §1 verbatim at enlarged scale. Flag the central sentence as the only NIL second-person utterance with a 0.25 pt hairline rule 4 mm under it and a 6 pt caption: `THE ONLY NIL SURFACE THAT ADDRESSES YOU`. |
| 8 | Serial and issuance metadata block | Standalone presentation of the serial format `YYYY-MM-A-NNNNN` plus the bylaw-reference convention | §1 (serial number format), §1 (bylaw reference) | x: 340-405, y: 170-235 | Courier Prime 7 pt, all caps, +50 tracking, soot black on warm white. Specimen line in Courier Prime 9 pt, +50 tracking, soot black. | Two stacked lines: format string (e.g. `YYYY-MM-A-NNNNN`) over a sample instance (`2026-05-A-00471`). A third line shows the bylaw line variant (`ISSUED UNDER NIL BYLAW §3.2`). |
| 9 | Brand sign-off | NIL logotype at small scale plus the canonical brand sign-off line `Signed, NIL` | §1 (receipt sign-off), §6 brand spec §6 | x: 340-405, y: 245-290 | Logotype: Helvetica Neue Light 14 pt, +200 tracking. Sign-off line: serif 8 pt, italic-free per §1, centred under logotype. | Sits in the bottom-right corner of the live area as the closing mark on the spread. Echoes the receipt's own sign-off. |
| 10 | Cool grey footer band | Footer with NIL brand legal line and the receipt-machine bylaw line repeated | §1 (bylaw line), §6 brand spec §10 (footer convention) | x: 15-405, y: 282-292 | Cool grey #C8C5BE band 10 mm tall. Helvetica Neue Light 6 pt, +50 tracking, soot black. Two text frames: left frame (BATCH_LABEL_RECEIPT) Courier Prime 7 pt; right frame (FOOTER_LEGAL) Helvetica Neue Light 6 pt centred. | Mirrors the footer band in nil_spread_buildable.md §2 Zone 10 for visual continuity across the artifact set. |
| 11 | Kiosk screen-state | N/A | §3 (setup configuration: "No screens. No display." per §5 principle 5) | n/a | n/a | The kiosk has no screen by spec. This row exists only to confirm the absence is a documented refusal, not an oversight. |
| 12 | Trim and bleed marks | n/a (production marks) | n/a | All four corners | n/a | 3 mm bleed if printing; otherwise omit. |

Zone count: 10 build zones (1–10) plus screen-state absence (11) and production marks (12). Within the spec's 8–14 zone band.

## 3. Copy blocks

Every block is keyed by ID. Paste verbatim into the Figma text frame indicated by zone number in §2. Line breaks are written as actual line breaks below. Character counts include spaces but exclude line breaks.

### CAPTION_STRIP
- Zone 1, Source [USER ACTION].
- [USER ACTION: write this line in NIL voice or leave blank. Suggested constraints: third-person, no imperatives, no second-person, does not name the artifact as receipt, machine, or thesis project. Single line, ≤80 characters. Otherwise leave blank.]

### LOGO_PRIMARY
- Zone 2, Source receipt machine spec §1 (receipt header), brand spec §6 product name.
- Characters: 3.
- Lines: 1.

```
NIL
```

### LOGO_SUBLINE
- Zone 2, Source brand spec §6 product name.
- Characters: 19.
- Lines: 1.

```
The Adequacy Receipt
```

### DIAGRAM_LABELS
- Zone 4, Source §3 (interaction in the documentary), §2 (1.2s delay).
- Three labels in sequence, set in Helvetica Neue Light 7 pt, all caps, +50 tracking.

```
PRESS
WAIT
RECEIVE
```

### RECEIPT_SAMPLE_PRIMARY
- Zone 5, Source §1 verbatim. Reproduce the §1 vertical hierarchy block exactly.
- Serif throughout. Central sentence at largest size per §1.
- Lines: 9 (with two empty lines for spacing).
- Characters: 145 (incl. spaces).

```
        N I L
   ─────────────
   Issued        Friday, 3 May, 14:27
   Serial        2026-05-A-00471

   You have already
   done enough today.

   ─────────────
   Signed, NIL
   Issued under NIL Bylaw §3.2
```

### RECEIPT_SAMPLE_SECONDARY
- Zone 6, Source §1 (layout) + §1 copy variant 8 + §1 bylaw variant §7. Serial randomised per §1 (last five digits replaced).
- Serif throughout. Central sentence at largest size per §1.
- Lines: 9.

```
        N I L
   ─────────────
   Issued        Tuesday, 19 May, 09:12
   Serial        2026-05-A-00832

   This is the only confirmation
   that will be issued.

   ─────────────
   Signed, NIL
   Issued under NIL Bylaw §7
```

(Date `Tuesday, 19 May, 09:12` is illustrative within the specimen and follows §1's European long-form date convention. Serial suffix `00832` is illustrative and follows §1's five-digit zero-padded randomisation. [USER ACTION: confirm specimen date and serial or substitute any valid §1-compliant values.])

### RECEIPT_TYPOGRAPHY_SPECIMEN
- Zone 7, Source §1 verbatim (same hierarchy as RECEIPT_SAMPLE_PRIMARY, enlarged for legibility).
- Same content as RECEIPT_SAMPLE_PRIMARY; the specimen displays the receipt content at larger scale.

```
        N I L
   ─────────────
   Issued        Friday, 3 May, 14:27
   Serial        2026-05-A-00471

   You have already
   done enough today.

   ─────────────
   Signed, NIL
   Issued under NIL Bylaw §3.2
```

### RECEIPT_TYPOGRAPHY_CAPTION
- Zone 7 caption sitting under the central sentence on a 0.25 pt hairline rule. Calls out the second-person exception declared in brand spec §6 ("The receipt is the brand's only place where second-person address is used.").
- Helvetica Neue Light, 6 pt, all caps, +50 tracking, soot black.
- Characters: 41.

```
THE ONLY NIL SURFACE THAT ADDRESSES YOU
```

### SERIAL_FORMAT_BLOCK
- Zone 8, Source §1 (serial number format) verbatim.
- Three stacked lines in Courier Prime, +50 tracking, soot black.
- Line 1 (format string), 7 pt all caps; line 2 (specimen instance), 9 pt; line 3 (bylaw line), 7 pt all caps.

```
YYYY-MM-A-NNNNN
2026-05-A-00471
ISSUED UNDER NIL BYLAW §3.2
```

### SIGN_OFF_LOGO
- Zone 9, Source §1 (Signed, NIL line), brand spec §6.
- Logotype reuses LOGO_PRIMARY at 14 pt.
- Sub-line below logo: serif 8 pt, centred.
- Characters in sub-line: 10.

```
Signed, NIL
```

### BATCH_LABEL_RECEIPT
- Zone 10 (left side of the footer band). Source §1 bylaw line verbatim.
- Courier Prime, 7 pt, all caps, +50 tracking, soot black.
- Characters: 29.

```
ISSUED UNDER NIL BYLAW §3.2
```

### FOOTER_LEGAL
- Zone 10 (centre of the footer band). Source brand spec §6 (canonical brand sign-off rationale, paraphrased into the same single line used in nil_spread_buildable.md FOOTER_LEGAL for set continuity).
- Helvetica Neue Light, 6 pt, +50 tracking, mixed case, centred.
- Characters: 57.

```
Made in Italy. NIL is not a wellness product; NIL is a position.
```

(This line is verbatim from artifact_nil_brand_spec.md §10 footer and is reused here for visual continuity across the NIL artifact set. Brand spec §6 establishes the receipt as a NIL surface, so the line applies without modification.)

## 4. Asset preparation checklist

Assets must exist before the spread can be assembled. Estimate is for one designer working in Figma plus a digital render or photograph for the hardware mock.

1. **Font files installed**: Helvetica Neue Light, Helvetica Neue Regular, Courier Prime, plus the chosen serif for the receipt body per §1 (Cormorant or Source Serif as the free recommendation). **0.25 h.** Local install only.
2. **NIL logotype as a reusable component** in Figma. **0 h** if already built for the NIL spread; otherwise 0.5 h.
3. **Hardware mock asset for Zone 3**. Two routes:
   - **Photographic route**: assemble the §3 kiosk (80mm thermal printer, button, A3 NIL signage, optional walnut plate) and photograph straight-on, soft side light per §3, on the documentary surface. 300 dpi raster. **3 h** including build and shoot. Physical photography.
   - **Digital render route**: 3D model the printer + button + signage in a Figma 3D plugin or in Blender, render straight-on on warm white background. **2.5 h.** Digital render.
   Recommended: photographic, because the kiosk physically exists per §3 production plan and the photograph doubles as documentary still.
4. **Interaction diagram for Zone 4**: three icons (user silhouette, filled square, receipt rectangle) plus two arrows plus three labels. Built as flat vectors in Figma. **0.5 h.** Digital.
5. **Receipt sample render, primary (Zone 5)**: render of an 80 × 120 mm receipt in the §1 typography using RECEIPT_SAMPLE_PRIMARY copy. Either typeset directly in Figma at 1:1 scale (recommended for fidelity), or photograph an actual thermal-printed receipt from the §3 kiosk and scan at 300 dpi. **1 h** for typeset; **1.5 h** for printed-and-scanned. Either route acceptable. Photograph preferred if the kiosk is already running for §3.
6. **Receipt sample render, secondary (Zone 6)**: same as item 5 with RECEIPT_SAMPLE_SECONDARY copy. **0.5 h** marginal cost if reusing the typeset template from item 5. Digital or physical photography route same as item 5.
7. **Receipt typography specimen for Zone 7**: enlarged version of the receipt content using RECEIPT_TYPOGRAPHY_SPECIMEN copy. Direct typeset in Figma. **0.5 h.** Digital.
8. **Serial and metadata block for Zone 8**: three-line Courier Prime typeset. **0.25 h.** Digital.
9. **Brand sign-off lockup for Zone 9**: reuse logotype component plus a serif sub-line. **0.25 h.** Digital.
10. **Cool grey footer band**: 10 mm tall, full live width, with BATCH_LABEL_RECEIPT and FOOTER_LEGAL typeset. **0.25 h.** Digital.

Total asset preparation, photographic route on Zone 3 and item 5: **6 h**.
Total asset preparation, all-digital path: **4.5 h**.
Spread assembly once assets exist: **1.5 h**.
Combined target: **6 h** full build, **4 h** with cuts.

## 5. Production order

Build in this exact order in Figma. Each step assumes the previous step is complete.

1. **Create the artboard.** A3 landscape (420 × 297 mm). Add 15 mm margin guides on all four sides. Set the 12-column grid with 5 mm gutter inside the margins. Set the 4 mm baseline grid.
2. **Set up the variable collection.** Three colour variables (`warm-white` #F8F4ED, `soot-black` #1A1A18, `cool-grey` #C8C5BE) per artifact_nil_brand_spec.md §5. Reuse the collection built for the NIL spread if available.
3. **Create text styles** per artifact_nil_brand_spec.md §3 typography table, plus one additional style `receipt/serif-body` and `receipt/serif-display` for the receipt typography per receipt machine spec §1. Name them `nil/logotype`, `nil/display`, `nil/body`, `nil/caption`, `nil/mono`, `receipt/serif-body`, `receipt/serif-display`. Bind to the soot-black variable by default.
4. **Place the caption strip** in Zone 1 using CAPTION_STRIP. Leave blank if [USER ACTION] is not resolved.
5. **Place the NIL logotype lockup** in Zone 2 using LOGO_PRIMARY and LOGO_SUBLINE.
6. **Reserve a raster placeholder** for Zone 3 (hardware mock). Use a 50 % grey rectangle at the exact coordinates while the render or photograph is being prepared.
7. **Build the interaction diagram** in Zone 4 as a flat vector group: user icon, button icon, receipt icon, two arrows, three DIAGRAM_LABELS underneath each step.
8. **Typeset the receipt samples** in Zone 5 (RECEIPT_SAMPLE_PRIMARY) and Zone 6 (RECEIPT_SAMPLE_SECONDARY) at 1:1 scale. Centre-align. If photographing real thermal-printed receipts instead, leave raster placeholders here until prints arrive.
9. **Typeset the receipt typography specimen** in Zone 7 (RECEIPT_TYPOGRAPHY_SPECIMEN), then add the 0.25 pt hairline rule and RECEIPT_TYPOGRAPHY_CAPTION under the central sentence.
10. **Typeset the serial format block** in Zone 8 (SERIAL_FORMAT_BLOCK).
11. **Place the brand sign-off lockup** in Zone 9 using SIGN_OFF_LOGO copy.
12. **Add the cool grey footer band** spanning Zone 10. Place BATCH_LABEL_RECEIPT on the left and FOOTER_LEGAL centred.
13. **Drop in the Zone 3 render or photograph** once available. Replace placeholder.
14. **Final QA pass.** Check: only three colours in use; no bold weights anywhere; no exclamation marks; no second-person address anywhere except inside the receipt body itself; no copy that names NIL or the receipt as parody, conceptual art, or thesis artifact; the kiosk mock matches the §3 form factor exactly; receipt serials are §1-compliant; date format follows §1 European long-form; the spread reads as a real brand artifact to a viewer who has not been briefed.
15. **Export.** 300 dpi PDF (`receipt-machine-sheet-v1.pdf`) and 72 dpi PNG (`receipt-machine-sheet-v1.png`) into `writings/images/`. Save the Figma source alongside.

## 6. Anti-goals

Restated as a QA checklist for the pass at step 14.

- No satire markers. No winks, no joke names, no ironic typography, no exclamation marks, no question marks anywhere on the spread.
- No expansion beyond the three declared colours (warm white, soot black, cool grey).
- No bold weights. No drop caps. No ornaments. Hairline rules only where declared (under RECEIPT_TYPOGRAPHY_CAPTION and inside the receipt samples themselves per §1).
- No second-person address anywhere on the spread except inside the receipt body itself (RECEIPT_SAMPLE_PRIMARY, RECEIPT_SAMPLE_SECONDARY, RECEIPT_TYPOGRAPHY_SPECIMEN). Brand spec §6 establishes the receipt as the only NIL surface where second-person address is permitted. The caption strip, the interaction diagram labels, the footer, and any other copy on the spread must remain third-person or institutional.
- No copy that names the receipt as conceptual art, parody, critical design, or thesis artifact. The artifact must read as a real brand product at first glance.
- No invented physical dimensions, materials, or finish beyond what is in receipt machine spec §1 (receipt 58mm or 80mm wide, 80–120mm tall, thermal stock) and §3 (printer, button, A3 signage, optional walnut plate).
- No kiosk screen, display, animation, or screen-state. §3 explicitly states no screens. The kiosk has one button and one printer; nothing else.
- No QR code, no URL, no follow-up CTA, no email capture on the receipt or anywhere on the spread. Brand spec §6 makes this explicit: "no CTA, no follow-up URL, no QR code on the receipt itself".
- No reversed logotype (white on dark). Warm white is the only background.
- No additional copy variants beyond the two used in Zones 5 and 6. Other variants exist in receipt machine spec §1 but are not displayed on the spread.

## 7. Cuts ladder

If production time collapses from 6 h to 4 h, drop zones in this order. The floor preserves the minimum that still reads as a NIL brand artifact.

1. **First cut: drop the secondary receipt sample (Zone 6).** Saves ~0.5–1.5 h depending on route. Reflow: extend Zone 5 (primary receipt sample) rightward to fill the x: 15-185 range, scaled to 1.5× while preserving the 1:1 print width of 80 mm. Net effect: one receipt sample at slightly larger display size, plus the typography specimen in Zone 7. The spread still demonstrates the receipt artifact and its serial variation through Zone 8.
2. **Second cut: drop the interaction diagram (Zone 4).** Saves ~0.5 h. Reflow: extend Zone 2 (logotype lockup) downward to occupy the freed space and enlarge LOGO_PRIMARY. The spread loses the visualised PRESS/WAIT/RECEIVE flow; the ritual integrity of the 1.2s delay (§5 principle 2) is then carried only by the receipt sample plus the hardware mock, not by an explicit diagram.
3. **Third cut: reduce Zone 7 (receipt typography specimen) to a smaller caption strip.** Saves ~0.25 h. Replace the enlarged specimen with a single line: the central sentence at 12 pt serif, plus RECEIPT_TYPOGRAPHY_CAPTION underneath. The hairline rule stays. The second-person exception is still named; the rest of the receipt's hierarchy is no longer specimen'd at scale.

After all three cuts the spread contains: logotype lockup, hardware mock of the kiosk, one receipt sample at 1:1, a compressed typography caption flagging the second-person exception, the serial and metadata block, the brand sign-off, and the footer band. This is the floor: hardware mock + one receipt + brand sign-off + serial format + footer. Below this the artifact does not read as a brand artifact and should not ship.

## 8. Confirmation criteria

The document is complete and the spread is buildable when:

- A designer with chapter4_receipt_machine.md and Figma access can build the A3 spread from §2, §3, and §5 of this document without further questions.
- Every text element on the spread has a literal copy block above (LOGO_PRIMARY through FOOTER_LEGAL), or is marked `[USER ACTION]` if the spec does not supply the copy.
- Every physical-form decision (printer size, button placement, signage, optional plate) traces back to receipt machine spec §3 without invention.
- Every receipt-form decision (typography, serial format, bylaw reference, copy variant, date format, dimensions) traces back to receipt machine spec §1 without invention.
- The second-person address rule from brand spec §6 holds: second-person language appears only inside the receipt body specimens, nowhere else on the spread.
- The cuts ladder in §7 reduces the build to a 4 h floor while preserving brand legibility.
- The QA pass at step 14 of §5 finds no bold weights, no fourth colour, no satire markers, no exclamation marks, no second-person address outside the receipt body, no kiosk screen, no QR or URL on the receipt, and no copy that names the receipt as conceptual art or thesis artifact.
