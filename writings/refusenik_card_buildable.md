---
title: Refusenik card, buildable mock
purpose: Convert refusenik_card_apartment_spec.md Part A into a two-frame Figma build a designer can execute in 3 to 4 hours. Layout document only. Card voice and copy are not re-authored here; everything traces to the spec by section number.
source of truth: writings/refusenik_card_apartment_spec.md (Part A)
deliverable: one ID-1 card, two sides, print-ready PDF (300 dpi, CMYK + spot white) plus physical mock; source saved as refusenik-card-source.fig in writings/images/
turnaround: 3 to 4 hours
register: information
register_rationale: >
  The card's content is the back declaration block plus the front type line. The
  empty zones (name, signature, issuer mark, serial, terms) are part of the
  argument and are read against the present text. Not art, because the absences
  only register against the copy that is read; not functional, because the card
  is carried, not used.
---

# Refusenik card buildable mock

## 1. Canvas and what is being built

Two Figma frames sit side by side on one page. Each frame is ID-1, 85.6 by 53.98 mm, rounded corners r = 3.18 mm (ISO/IEC 7810; spec §A.1). Frame 1 is the front, Frame 2 is the back. Bleed 3 mm on all sides of each frame. Safe area inset 3 mm from trim. Margins inside the live area are 6 mm top and 6 mm left for the back text block (spec §A.4.1); the front carries one optically centred line and has no margin grid. The card is built in its own variable collection, not in the thesis page template or the NIL brand sheet file: NIL is the warm-white brand register, the card is the matte-black persona register. The two registers belong to one ecosystem (chapter4_world.md; spec §A.1, §A.2) and are kept on separate Figma surfaces so the chromatic inversion is built, not faked.

## 2. Element placement plan

Eight zones across two frames. Coordinates are mm from top-left of the relevant trimmed side (origin at the trim corner). Vacant zones (2, 3, 6, 7, 8) are part of the artifact's argument and are listed so the QA pass can verify each is empty, not forgotten.

| # | Zone | Side | Content | Source in `refusenik_card_apartment_spec.md` | Coordinates (mm, x / y) | Type spec | Notes |
|---|------|------|---------|---|---|---|---|
| 1 | Card type designation | Front | `REST IS NOT RECOVERY` | §A.3.2 (recycled from may22-master.md §4.4.1 figure caption) | x: 6-79.6, y: 22-30 | Helvetica Neue Light, 11 pt, +200, all caps, warm white #F8F4ED on soot black #1A1A18 | Baseline optically centred on the card's vertical midline. Confirm letterspacing 200/1000 em. |
| 2 | Card holder identifier (absent) | Front | No name, no signature, no slot | §A.3.2 locked decision 1; §A.6 | x: 50-79.6, y: 38-48 | n/a | Empty by spec. The vacant zone reads as the field a credentialing card would fill, deliberately unfilled. |
| 3 | Issuer mark (absent) | Front | No logo, no logomark, no sigil | §A.3.3; §A.6 | x: 6-30, y: 38-48 | n/a | Empty by spec. Matte-black soft-touch substrate carries no ink in this zone. |
| 4 | Back declaration, stanza 1 | Back | `NIL is not a wellness product. / NIL is a position.` | §A.4.2 lines 1-2 (artifact_nil_brand_spec.md §9 verbatim) | x: 6-71, y: 6-15 | Helvetica Neue Regular, 7 pt, 9 pt leading, warm white on soot black, left-aligned, ragged right | Block width max 65 mm, total block height max 25 mm. |
| 5 | Back declaration, stanza 2 | Back | `This card is carried, not used. / Already enough.` | §A.4.2 line 3 user-authorised 2026-05-26 (locked); line 4 from may22-master.md §4.5.6 trimmed | x: 6-71, y: 19-28 | Helvetica Neue Regular, 7 pt, 9 pt leading, warm white on soot black | Separated from stanza 1 by one blank line (4 mm gap at 9 pt leading). |
| 6 | Signature line (refused) | Back | No signature panel, no signature line | §A.4.3; §A.6 | x: 6-79.6, y: 33-43 | n/a | Empty by spec. The refusal of a signature line is the second register of the refusal. |
| 7 | Serial or issuance marker (refused) | Back | No serial, no barcode, no magstripe, no member ID | §A.4.1; §A.5 | x: 6-79.6, y: 43-48 (lower band) | n/a | Empty by spec. Substrate carries no magstripe (§A.1). |
| 8 | Footer legal copy (refused) | Back | No terms, no jurisdiction line, no expiry, no "property of" disclaimer | §A.4.3; §A.4.4 step 5 | x: 6-79.6, y: 43-48 (lower band, same band as Zone 7) | n/a | Empty by spec. The card refuses the legal-disclaimer genre by stating no terms, not by stating refused terms. Do not insert `[USER ACTION]`. |
| 9 | Bleed and trim marks | Both | Production marks | §A.1; §A.7 line 1 | All four corners of each frame | n/a | 3 mm bleed extends the matte black field beyond trim on all sides. Corner crop marks outside the bleed only. Corner radius r = 3.18 mm in the export. |

## 3. Copy blocks

Every block is keyed by ID. Paste verbatim into the Figma text frame indicated by the zone number in §2. Do not retype: copy and paste from this section to preserve the exact glyphs.

### CARD_FRONT_TYPE

- Zone 1, Source spec §A.3.2.
- Characters: 21. Lines: 1.

```
REST IS NOT RECOVERY
```

### CARD_FRONT_NAME

- Zone 2, Source spec §A.3.2 decision 1 (locked 2026-05-26).
- Locked: no copy. Do not insert text. Do not insert `[USER ACTION]`.

### CARD_FRONT_MARK

- Zone 3, Source spec §A.3.3.
- Locked: no copy, no logomark.

### CARD_BACK_DECLARATION

- Zones 4 and 5 together, Source spec §A.4.2.
- Four lines, two stanzas, one blank line between stanzas. Characters: 109.
- Sources by line: lines 1 and 2 from artifact_nil_brand_spec.md §9 (NIL Box back of lid) verbatim, split for the card's typographic block; line 3 user-authorised 2026-05-26, locked here as the canonical Refusenik card line; line 4 from may22-master.md §4.5.6 documentary end title trimmed of brand prefix.

```
NIL is not a wellness product.
NIL is a position.

This card is carried, not used.
Already enough.
```

### CARD_BACK_SERIAL

- Zone 7, Source spec §A.4.1. Locked: no copy.

### CARD_BACK_FOOTER

- Zone 8, Source spec §A.4.3, §A.4.4. Locked: no copy.

No italic appears on the card. Italic is reserved in the NIL system for product nouns held at arm's length (artifact_nil_brand_spec.md §6, axiom 8); none of the four lines is a product noun (spec §A.4.2). No bold weights. No drop caps. No numbers (no member ID, no edition count, no date).

## 4. Print spec

The spec locks substrate, finish, and ink (§A.1). The only open production decision is the choice of printer.

| Spec | Value | Source |
|---|---|---|
| Format | ID-1, 85.6 × 53.98 mm, r = 3.18 mm | spec §A.1; ISO/IEC 7810 |
| Thickness | 0.76 mm | spec §A.1 |
| Substrate | PVC card, soft-touch matte black coating, both sides | spec §A.1 |
| Print process | Single white silkscreen or thermal foil on black; no offset, no four-colour | spec §A.1 |
| Ink | Warm white #F8F4ED (the NIL background warm white, used as the inside-out of a NIL surface) | spec §A.2 |
| Edge | Cut edge, no bevel, no metallic foil | spec §A.1 |
| Surface variant | None: no embossing, no debossing, no spot UV | spec §A.1, §A.6 |
| Quantity | 50 minimum on most lines | spec §A.7 |
| Sourcing | A printer that handles soft-touch matte black PVC with white silkscreen. Spec names Moo Luxe range, or an Italian local printer that produces hotel keycards. | spec §A.7 |

Finish is locked to soft-touch matte black with white silkscreen. The matte vs. soft-touch vs. uncoated choice is not open: the spec selects soft-touch matte black because it is the same finish used on Bevel hardware (§A.1), and the choice is load-bearing for the chromatic inversion argument (§A.2). Embossing, debossing, and spot UV are excluded (§A.6) because they read as credit-card or club tier registers.

## 5. Asset preparation checklist

1. **Font files installed**: Helvetica Neue Light, Helvetica Neue Regular. Garamond Premier Pro Italic is not used on this artifact. **0.25 h.**
2. **Two ID-1 frames** at 85.6 by 53.98 mm with 3 mm bleed and r = 3.18 mm. **0.25 h.**
3. **Variable collection**: `refusenik/soot-black` #1A1A18, `refusenik/warm-white` #F8F4ED. Standalone, no import from the thesis or NIL collections. **0.25 h.**
4. **Text styles**: `refusenik-card/primary` (Helvetica Neue Light, 11 pt, +200, all caps, warm-white fill) and `refusenik-card/back-body` (Helvetica Neue Regular, 7 pt, 9 pt leading, warm-white fill). **0.25 h.**
5. **Compose Frame 1 (front)** with CARD_FRONT_TYPE. **0.5 h.**
6. **Compose Frame 2 (back)** with CARD_BACK_DECLARATION, four lines, two stanzas. **0.5 h.**
7. **Crop marks and bleed** outside the trim on both frames. **0.25 h.**
8. **Print-ready PDF export**, 300 dpi, CMYK with one spot white channel. **0.5 h.**
9. **Source save** as `refusenik-card-source.fig` in `writings/images/` (§A.7). **0.25 h.**
10. **Photograph one finished card** on warm white linen for the §4.4.4 figure, matching the NIL Envelope flat-lay grammar (artifact_nil_brand_spec.md §11; §A.7). **1 h** after printer turnaround. Off the 3-to-4-hour build path.

Total Figma build, excluding the post-print photograph: **3 h**.

## 6. Production order

1. **Create Frame 1 (front).** ID-1 at 85.6 by 53.98 mm, r = 3.18 mm, 3 mm bleed. Background fill `refusenik/soot-black`, extending into bleed.
2. **Create Frame 2 (back).** Same canvas. Same background fill.
3. **Set up the variable collection** per §5 step 3.
4. **Create text styles** per §5 step 4. Bind fills to `refusenik/warm-white`.
5. **Place CARD_FRONT_TYPE in Frame 1, Zone 1**, baseline optically centred on the vertical midline. Confirm letterspacing 200/1000 em.
6. **Confirm Zones 2 and 3 on Frame 1 are empty.** No placeholders. No guides visible on export.
7. **Place CARD_BACK_DECLARATION in Frame 2, Zones 4 and 5**, anchored at x = 6 mm, y = 6 mm from trim. Two stanzas, one blank line between (4 mm gap). Block width max 65 mm, height max 25 mm.
8. **Confirm Zones 6, 7, 8 on Frame 2 are empty.** The lower two-thirds of the back carries no ink.
9. **Add crop marks and bleed indicators** outside the trim. No marks inside the live area.
10. **Final QA pass.** Run §7 anti-goals checklist.
11. **Export.** 300 dpi PDF, CMYK with one spot white channel, named `refusenik-card-v1.pdf` into `writings/images/`. Save the Figma source as `refusenik-card-source.fig` alongside.

## 7. Anti-goals

QA checklist. Run at step 10 of §6.

- **Must not read as a real corporate ID.** No name field, no employee number, no chip, no magstripe, no holographic seal, no jurisdiction line.
- **Must not read as a parody ID.** No winking copy, no joke names, no fake serial. The card refuses the parody register as firmly as the credentialing register.
- **Must not read as a brand loyalty card.** No "member since," no tier indicator, no founder series numbering, no edition count, no points balance.
- **Must not read as a NIL artifact.** No NIL logotype on either side. The card lives in the NIL system through type and chromatic inversion only (§A.2, §A.6).
- **No badge or accreditation register.** No laurel wreaths, no embossed seals, no chevrons, no "certified" copy.
- **No app pairing or digital function.** No QR code, no NFC chip, no URL, no "scan to activate" copy, no companion-app reference.
- **No bold weights, no drop caps, no italic.**
- **No numbers anywhere.** No member ID, no expiry, no edition, no batch code.
- **No name slot, no signature panel, no expiry** (§A.6).

## 8. Cuts ladder

1. **First cut: skip the printer order, ship a digital mock only.** The Figma source plus a 300 dpi PNG of each side is sufficient for Figure 4.2 of §4.4.4. Saves the printer turnaround and the 50-unit minimum. The post-print photograph (§5 item 10) becomes a Figma mockup rendered on a warm white linen texture plate.
2. **Second cut: back design dropped to TBD.** Ship Frame 1 only as a single image. The card is then represented by its primary line (CARD_FRONT_TYPE) and the matte-black field. The back is marked `[TBD: see refusenik_card_apartment_spec.md §A.4]` in the figure caption.

Floor: front design only (Frame 1 complete), back marked TBD. Below this the artifact does not function as a card object and should not appear in Figure 4.2.

## 9. Confirmation criteria

The document is complete and the card is buildable when:

- A designer with `refusenik_card_apartment_spec.md` and Figma access can build the two frames from §2, §3, and §4 without further questions.
- Every text element on the card has a literal copy block above (CARD_FRONT_TYPE, CARD_BACK_DECLARATION). Refused-by-spec zones (CARD_FRONT_NAME, CARD_FRONT_MARK, CARD_BACK_SERIAL, CARD_BACK_FOOTER) are listed as locked-empty, not as `[USER ACTION]`.
- The QA pass at step 10 of §6 finds no NIL logotype, no name slot, no signature line, no serial, no italic, no bold, no numbers.
- The print spec at §4 carries one open question only (printer sourcing), which is a procurement step, not a design step.
- The cuts ladder in §8 reduces the build to a digital-only floor while preserving the front line as the artifact's minimum legible state.
