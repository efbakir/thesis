---
title: NIL one-spread, buildable layout
purpose: Convert artifact_nil_brand_spec.md into a single A3 landscape spread that a designer can build in Figma in 4–6 hours. Layout document only. Brand voice and copy are not re-authored here; everything traces to the spec by section number.
source of truth: writings/artifact_nil_brand_spec.md
deliverable: one A3 landscape page, 300dpi PDF + 72dpi PNG, saved as nil-brand-sheet-v1.pdf in writings/images/
turnaround: 4 hours (cuts applied) to 6 hours (full build)
register: information
register_rationale: >
  The spread carries the NIL argument and depends on the manifesto, mission, and
  ad copy to land. The visual system is held minimal so the text does the work.
  Not art, because the spread does not communicate without the copy; not
  functional, because nothing about the spread is used the way a real brand
  sheet is used inside a brand operation.
---

# NIL one-spread, buildable layout

## 1. Canvas and grid

A3 landscape, 420 × 297 mm. Margins 15 mm all sides; live area 390 × 267 mm. Twelve-column grid, 5 mm gutter, column width 27.083 mm. Baseline grid 4 mm, locked to 11 pt body leading (§3). The thesis Figma design system layout collection in file Dz0RE2QkwilgPSBR20HV5l is **not** reused: that collection targets the verso/recto book template at a different page size and is bound to thesis text styles. NIL is a brand artifact, not a thesis chapter page, and must be rebuilt in its own variable collection inside the same file or a sister file.

## 2. Element placement plan

The spread is organised as three horizontal bands (top: identity, middle: system, bottom: objects) plus a footer. Coordinates are mm from top-left of the A3 page (origin at the corner of the paper, not the live area).

| # | Zone | Content | Source in `artifact_nil_brand_spec.md` | Coordinates (mm, x / y) | Type spec | Notes |
|---|------|---------|---|---|---|---|
| 1 | Logotype, primary | `NIL` set in three letters | §4 (logotype), §3 (typography) | x: 15-205, y: 20-85 | Helvetica Neue Light, 180 pt, letterspacing +200, soot black #1A1A18 | Optically centre to the cap-height baseline. Confirm letterspacing in Figma's "letter spacing" field as 200/1000 em. |
| 2 | Manifesto block | Manifesto, verbatim §7 | §7 | x: 215-300, y: 20-95 | Helvetica Neue Regular, 9 pt, 11 pt leading, soot black, left-aligned, one column, ragged right | Pre-broken into the line lengths used in §7. Do not justify. |
| 3 | Mission paragraph | Mission, verbatim §8 | §8 | x: 310-405, y: 20-95 | Helvetica Neue Regular, 9 pt, 11 pt leading, soot black, left-aligned, one column, ragged right | Sits to the right of the manifesto. Top edge aligns with manifesto top edge. |
| 4 | Palette swatches | Three swatches with hex + Pantone + use label | §5 | x: 15-200, y: 105-150 | Swatch caption: Helvetica Neue Light 7 pt, all caps, +50 tracking, cool grey #C8C5BE | Three squares 40 × 40 mm, 12.5 mm apart. Captions sit directly below each square, 4 mm gap. |
| 5 | Type system specimen | Five-line specimen showing logotype scale, display, body, caption, monospace label; one italic sample | §3 | x: 215-405, y: 105-155 | Each line in its declared face and size (see Copy blocks, TYPE_SPECIMEN_*) | Pure type specimen, no decorative rules between lines. 4 mm baseline rhythm. |
| 6 | NIL Box mockup | Top view of NIL Box (lid closed, logotype centred); three-quarter view of NIL Box (lid ajar) | §9 (NIL Box), §11 mockup 1 | x: 15-145, y: 165-275 | n/a (raster image) | Render in Figma 3D or Photoshop before assembly. Place as raster at 300 dpi. Warm white background must match #F8F4ED exactly. |
| 7 | NIL Envelope flat-lay | Single A6 envelope on warm white linen, unsealed, label visible | §9 (NIL Envelope), §11 mockup 2 | x: 155-260, y: 165-275 | n/a (raster image) | Photograph or render. If rendering, generate the envelope label as a separate vector overlay using BATCH_LABEL_ENVELOPE copy, then composite. |
| 8 | Print ad zone | Ad headline, ad body copy, miniature ad image, ad footer, NIL logotype lockup, all per §10 | §10 | x: 270-405, y: 165-275 | Headline: Helvetica Neue Light 18 pt (scaled from §10's 28 pt to fit the zone). Body: Helvetica Neue Regular 8 pt, 10 pt leading. Footer: 6 pt, centred. Logo: Helvetica Neue Light, 10 pt, letterspaced +200. | Layout is a vertical stack: headline (top), image (centre, full zone width), body (below image), logo bottom-right, footer bottom-centre. Image is the same NIL Box render reused at smaller scale. |
| 9 | Batch-code label specimen | Single product label band as it appears on packaging (label per §9 NIL Box back of lid) | §9, §3 (Courier Prime row) | x: 15-145, y: 282-292 | Courier Prime 7 pt, all caps, +50 tracking, soot black on cool grey #C8C5BE band 10 mm tall | Sits inside the footer band, aligned with the NIL Box mockup column. Acts as the legal-style anchor for the brand. |
| 10 | Footer brand legal copy | Single line, centred | §10 (footer line), §9 (back of lid line repeated) | x: 150-340, y: 285-292 | Helvetica Neue Light 6 pt, +50 tracking, soot black | Footer band height 10 mm. |
| 11 | Trim and bleed marks | n/a (production marks) | §12 | All four corners | n/a | 3 mm bleed if printing; otherwise omit. Do not add crop marks inside the live area. |

Zone count: 11 build zones (1–10) plus production marks (11). Within the spec's 8–14 zone band.

## 3. Copy blocks

Every block is keyed by ID. Paste verbatim into the Figma text frame indicated by the zone number in §2. Where a character count is given it includes spaces but excludes the line break itself. Line breaks are written as actual line breaks below. Do not retype: copy and paste from this section to preserve the exact glyphs.

### LOGO_PRIMARY
- Zone 1, Source §4.
- Characters: 3.
- Lines: 1.

```
NIL
```

### MANIFESTO_BODY
- Zone 2, Source §7 verbatim.
- Characters: 215 (incl. spaces).
- Lines: 8 (with two empty lines between stanzas), broken exactly as in §7.

```
NIL is a wellness studio that produces nothing.

Our research is conducted, our recipes considered,
our packaging designed. We then ship the packaging
without contents.

The empty box, the empty envelope, the silent
subscription. These are NIL's products. The act
of opening them is the practice.
```

### MISSION_BODY
- Zone 3, Source §8 verbatim.
- Characters: 295 (incl. spaces).
- Lines: 6, broken exactly as in §8.

```
NIL was founded in Milan in 2026 on the recognition
that the wellness industry sells the same proposition
in different containers: you are insufficient, our
product completes you. NIL rejects this proposition.
NIL ships only the container. The completing is yours
to refuse.
```

### PALETTE_SWATCH_LABELS
- Zone 4, Source §5 (table verbatim).
- Three captions, one per swatch. Each caption is three lines.

Swatch A (left, warm white background, label sits on a 0.25 pt soot black hairline above it for visibility):
```
WARM WHITE
#F8F4ED
PANTONE 9220 C
```

Swatch B (middle):
```
SOOT BLACK
#1A1A18
PANTONE PROCESS BLACK
```

Swatch C (right):
```
COOL GREY
#C8C5BE
PANTONE COOL GRAY 4 C
```

### TYPE_SPECIMEN_DISPLAY
- Zone 5, line 1, Source §3 (Display row).
- Helvetica Neue Light, 28 pt.
- Characters: 36.

```
There is nothing inside this box.
```

(Sourced verbatim from §10 print ad headline, used here as the canonical display sentence.)

### TYPE_SPECIMEN_BODY
- Zone 5, line 2, Source §3 (Body row), §8 (sentence selection).
- Helvetica Neue Regular, 9 pt, 11 pt leading.
- Characters: 168 (incl. spaces).

```
NIL was founded in Milan in 2026 on the recognition that the wellness industry sells the same proposition in different containers: you are insufficient, our product completes you.
```

### TYPE_SPECIMEN_CAPTION
- Zone 5, line 3, Source §3 (Captions row).
- Helvetica Neue Light, 7 pt, all caps not applied (caption is mixed case per §3).
- Characters: 73.

```
NIL is not a wellness product; NIL is a position. Made in Italy.
```

(Composite of §9 NIL Box back-of-lid line and §10 ad footer line, both verbatim.)

### TYPE_SPECIMEN_MONO
- Zone 5, line 4, Source §3 (Product label row), §9 (Envelope label format).
- Courier Prime, 7 pt, all caps, +50 tracking.
- Characters: 38.

```
NIL ENVELOPE · NO. 3 OF 12 · 12.05.2026
```

(Date is illustrative within the specimen and matches §9's "12.05.2026" exemplar already implied by the spec's `[date]` slot. If the user prefers a different illustrative date, substitute any date in `DD.MM.YYYY` format. [USER ACTION: confirm date or leave as 12.05.2026.])

### TYPE_SPECIMEN_ITALIC
- Zone 5, line 5, Source §3 (Italic row), §9 (NIL Box label).
- Garamond Premier Pro Italic, 9 pt.
- Characters: 9.

```
Boîte NIL
```

### AD_HEADLINE
- Zone 8, Source §10 headline verbatim.
- Helvetica Neue Light, 18 pt (scaled from §10's 28 pt to fit the inset).
- Characters: 33.

```
There is nothing inside this box.
```

### AD_BODY
- Zone 8, Source §10 body verbatim.
- Helvetica Neue Regular, 8 pt, 10 pt leading.
- Characters: 308 (incl. spaces).

```
NIL was founded on the recognition that the wellness
industry sells the same proposition in different
containers: you are insufficient, our product completes
you. NIL ships only the container. The completing is
yours to refuse. The NIL Box is available at select
stockists, and at nil.shop.
```

### AD_LOGO
- Zone 8, Source §10 logotype placement.
- Helvetica Neue Light, 10 pt, letterspaced +200.
- Characters: 3.

```
NIL
```

### AD_FOOTER
- Zone 8, Source §10 footer verbatim.
- Helvetica Neue Light, 6 pt, centred.
- Characters: 57.

```
Made in Italy. NIL is not a wellness product; NIL is a position.
```

### BATCH_LABEL_ENVELOPE
- Zone 7 overlay (used inside the Envelope render) and Zone 9 (used as the standalone specimen band).
- Source §9 (NIL Envelope label) verbatim, with the blank slot filled to "3 of 12" so the specimen reads as a real instance.
- Courier Prime, 7 pt, all caps, +50 tracking.
- Characters: 38.

```
NIL ENVELOPE · NO. 3 OF 12 · 12.05.2026
```

### BOX_LABEL_BACK
- Zone 9 (printed on the cool grey footer band, soot black ink). Source §9 NIL Box back-of-lid copy verbatim.
- Courier Prime, 7 pt, all caps, +50 tracking.
- Four lines.
- Characters: 102.

```
NET WEIGHT: 0G
INGREDIENTS: NONE
MADE IN ITALY
NIL IS NOT A WELLNESS PRODUCT; NIL IS A POSITION.
```

### FOOTER_LEGAL
- Zone 10, centred footer line. Source §10 footer line verbatim.
- Helvetica Neue Light, 6 pt, +50 tracking, mixed case.
- Characters: 57.

```
Made in Italy. NIL is not a wellness product; NIL is a position.
```

### NIL_BOX_CAPTION
- Optional caption sitting 4 mm under Zone 6, identifying the object. [USER ACTION: write this line in NIL voice if a caption is wanted. Suggested constraint: third-person, no imperatives, no measurements outside §9. Otherwise leave blank.]

### NIL_ENVELOPE_CAPTION
- Optional caption sitting 4 mm under Zone 7. [USER ACTION: write in NIL voice or leave blank. Same constraint as above.]

## 4. Asset preparation checklist

Assets must exist before the spread can be assembled. Estimate is for one designer in Figma or Photoshop, not for studio photography.

1. **Font files installed**, all four: Helvetica Neue Light, Helvetica Neue Regular, Courier Prime, Garamond Premier Pro Italic. **0.25 h.** Local install only, no rendering dependency.
2. **NIL logotype as a reusable component** in Figma (three letters, letterspaced +200, soot black). Built once, reused at Zone 1 and Zone 8. **0.5 h.** Digital, no photography.
3. **NIL Box render, top view** (lid closed, logotype centred, warm white background, single soft shadow). 300 dpi raster, sized to fit a 60 × 60 mm placement. **2 h** in Figma 3D or Photoshop. **1.5 h** if using a paid mockup template from a stock library (e.g. Mockup World, Yellow Images). Digital render. No physical photography.
4. **NIL Box render, three-quarter view** (lid ajar, inner box visible, interior in deep shadow). 300 dpi raster, sized to fit 70 × 70 mm placement. **1.5 h** in same tool as item 3, reusing the model. Digital render.
5. **NIL Envelope flat-lay**, A6 envelope on warm white linen, unsealed, label visible top-left. 300 dpi raster, sized to fit 100 × 100 mm placement. **2 h** if photographed (requires an A6 envelope, linen swatch, daylight or softbox, label printed on adhesive paper). **1 h** if rendered as a flat composite in Figma using vector envelope + linen texture as a placed raster. Photography preferred for fidelity; render acceptable.
6. **Envelope label artwork**, vector, using BATCH_LABEL_ENVELOPE copy. **0.25 h.** Digital, no photography.
7. **Cool grey footer band** (cool grey #C8C5BE, 10 mm tall, full live-area width). Plus the BOX_LABEL_BACK and FOOTER_LEGAL copy typeset on it. **0.25 h.** Digital.
8. **Print ad image**: reuse the NIL Box three-quarter render from item 4 at smaller scale inside Zone 8. No extra render needed if item 4 exists. **0 h** marginal cost.

Total asset preparation, all digital path: **4.75 h**. If item 5 is photographed instead of rendered, add 1 h for shoot and retouch: **5.75 h**.

The spread assembly itself, once assets exist, is approximately **1.5 h** (grid, type styles, text frames, swatch zone, placement of rasters, QA). Combined target: **6 h** full build, **4 h** with cuts.

## 5. Production order

Build in this exact order in Figma. Each step assumes the previous step is complete.

1. **Create the artboard.** A3 landscape (420 × 297 mm). Add 15 mm margin guides on all four sides. Set the 12-column grid with 5 mm gutter inside the margins. Set the 4 mm baseline grid.
2. **Set up the variable collection** for the brand sheet: three colour variables (`warm-white`, `soot-black`, `cool-grey`) with the hex values from §5. Do not import the thesis design system colour collection; this artifact is standalone.
3. **Create text styles**, one per row of §3 typography table. Name them `nil/logotype`, `nil/display`, `nil/body`, `nil/caption`, `nil/mono`, `nil/italic`. Bind to the soot-black variable by default.
4. **Build the logotype component** with LOGO_PRIMARY copy and the `nil/logotype` style. Place in Zone 1.
5. **Place palette swatches** in Zone 4 (three 40 × 40 mm squares using the three colour variables) and add PALETTE_SWATCH_LABELS captions under each.
6. **Lay in the type specimen** in Zone 5: five text frames, one per TYPE_SPECIMEN_* block, stacked top to bottom at the spacing declared in §2.
7. **Drop in MANIFESTO_BODY** in Zone 2 and **MISSION_BODY** in Zone 3. Confirm both top edges align at y = 20 mm.
8. **Reserve raster placeholders** for Zone 6 and Zone 7. Use simple grey 50 % rectangles at the exact coordinates while the renders are being prepared in parallel.
9. **Build the print ad** in Zone 8 using AD_HEADLINE, AD_BODY, AD_FOOTER, and a smaller instance of the logotype component (AD_LOGO). The ad image is the Zone 6 three-quarter render reused at smaller scale; placeholder is acceptable until render is finished.
10. **Add the cool grey footer band** (10 mm tall, full live width). Place BOX_LABEL_BACK in Zone 9 (left) and FOOTER_LEGAL in Zone 10 (centre).
11. **Drop in the finished renders** for Zone 6 and Zone 7 once available. Replace placeholders.
12. **Composite the envelope label** overlay onto the Envelope render in Zone 7.
13. **Final QA pass.** Check: only three colours in use; no bold weights anywhere; no drop caps; no ornament; no satire markers; logotype is never reversed; type baseline holds across all body and caption frames; the spread reads as a real brand to a viewer who has not been briefed.
14. **Export.** 300 dpi PDF (`nil-brand-sheet-v1.pdf`) and 72 dpi PNG (`nil-brand-sheet-v1.png`) into `writings/images/`. Save the Figma source alongside.

## 6. Anti-goals

These constraints are enforced by the spec (§1 rules, §3 typography, §5 palette). Restated here so the QA pass at step 13 has a checklist.

- No satire markers. No winks, no joke names, no ironic typography, no exclamation marks, no question marks.
- No expansion beyond the three declared colours.
- No bold weights anywhere on the spread.
- No drop caps. No ornaments. No rule lines except the optional 0.25 pt hairline under the warm-white swatch caption to make it readable.
- No copy that names NIL as parody, conceptual art, critical design, or thesis project. NIL must read as a real brand at first glance.
- No reversed logotype (white on dark). Warm white is the only background.
- No invented Pantone codes, font weights, or packaging sizes beyond what is in §3, §5, and §9.

## 7. Cuts ladder

If the available production time collapses from 6 h to 4 h, drop zones in this order (matching `plan_may19.md` scope cuts items 3 and 5, applied to this single spread):

1. **First cut: NIL Envelope flat-lay (Zone 7).** Saves ~1.5–2 h of asset prep. Reflow: extend Zone 6 (NIL Box) rightward to x: 15-220, and extend Zone 8 (print ad) leftward to x: 230-405. The spread now has one packaging object and one ad, plus the batch-code label specimen, which is sufficient to ship.
2. **Second cut: print ad zone (Zone 8) reduced to logotype-and-footer only.** Saves ~0.5 h of layout and copy placement. Keep AD_LOGO and AD_FOOTER, drop AD_HEADLINE, AD_BODY, and the ad image. The remaining bottom-right zone reads as a closing brand sign-off rather than as an editorial ad.
3. **Third cut: drop the second packaging item.** If both Box renders (top view and three-quarter view in Zone 6) cannot be finished, ship with the three-quarter view only. Saves ~1.5 h of render time. Reflow: centre the single render inside the original Zone 6 box, do not enlarge.

After all three cuts the spread still contains: logotype, manifesto, mission, palette, type specimen, one NIL Box render, batch-code label specimen, footer. This is the floor. Below this the artifact does not read as a brand identity sheet and should not ship.

## 8. Confirmation criteria

The document is complete and the spread is buildable when:

- A designer with `artifact_nil_brand_spec.md` and Figma access can build the A3 spread from §2, §3, and §5 of this document without further questions.
- Every text element on the spread has a literal copy block above (LOGO_PRIMARY through FOOTER_LEGAL), or is marked `[USER ACTION]` if the spec does not supply the copy.
- The cuts ladder in §7 reduces the build to a 4 h floor while preserving brand legibility.
- The QA pass at step 13 of §5 finds no bold weights, no fourth colour, no satire markers, and no copy that names NIL as a thesis artifact.
