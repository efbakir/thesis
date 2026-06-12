---
title: NIL Manifesto Print, buildable layout
purpose: Convert chapter4_nil_brand.md §3 into a single-sided, single-colour A4 foldout that ships with each empty NIL product and is reproduced as a thesis spread. Layout only; copy traces to source by section number.
source of truth: writings/chapter4_nil_brand.md §3 (manifesto), §7 Surface 3 (distribution); writings/artifact_nil_brand_spec.md §3 (typography), §4 (logotype), §5 (palette), §6 (voice), §10 (footer)
deliverable: A4 portrait, single-sided, single-colour, accordion tri-fold. Export as nil-manifesto-foldout-v1.pdf in writings/images/.
turnaround: 3 h with cuts to 5 h full build
register: information
register_rationale: >
  A foldout manifesto in stanza form. The artifact is the text. The visual
  treatment is one colour, one typeface, score-and-fold geometry that holds the
  reader on the copy. The art register would not require reading; this requires
  the manifesto to be read stanza by stanza in order.
---

# NIL Manifesto Print, buildable layout

## 1. Canvas, fold geometry, and registration

A4 portrait, 210 × 297 mm. Recommended over US Letter: NIL is positioned in Milan (artifact_nil_brand_spec.md §8). Single-sided, single-colour: soot black #1A1A18 on warm white #F8F4ED. No reverse.

Fold: accordion tri-fold on the long axis, two horizontal scores, three panels at 99 mm. Score 1 at y = 99 (valley), score 2 at y = 198 (mountain). Folded the sheet collapses to 210 × 99 mm; a second fold at x = 105 reaches 105 × 99 mm, fitting a C6 envelope without custom cutting.

Reading order: Panel A (y = 0–99), Panel B (y = 99–198), Panel C (y = 198–297). Reader unfolds top-to-bottom.

Cover panel when shipped folded: Panel C, carrying logotype, title, closing line, colophon.

Margins 12 mm outer edges, 10 mm clearance above and below each score so the fold does not cut a line of type. Baseline 4 mm, body leading 11 pt, matching nil_spread_buildable.md §1.

## 2. Panel placement plan

Coordinates in mm from the top-left of the A4 sheet. Panels A, B, C; zones numbered.

| # | Zone | Panel | Content | Source | Coordinates (mm, x / y) | Type spec | Notes |
|---|------|-------|---------|---|---|---|---|
| 1 | Manifesto stanzas 1–3 | A | First three stanzas | chapter4_nil_brand.md §3 | x: 12–198, y: 12–89 | Helvetica Neue Regular, 9 pt / 11 pt, soot black, ragged right | Stacked, 4 mm gap. |
| 2 | Manifesto stanzas 4–6 | B | Stanzas 4–6 | chapter4_nil_brand.md §3 | x: 12–198, y: 111–197 | Same as Zone 1 | Stacked, 4 mm gap. |
| 3 | Cover logotype | C | NIL logotype | artifact_nil_brand_spec.md §4 | x: 12–105, y: 210–235 | Helvetica Neue Light, 60 pt, +200 letterspacing, soot black | First mark visible when folded. |
| 4 | Cover title | C | "A Statement on Nothing" | chapter4_nil_brand.md §3 heading | x: 12–198, y: 244–258 | Helvetica Neue Light, 18 pt, soot black | 9 mm below logotype baseline. |
| 5 | Closing line | C | "NIL. Already enough." | chapter4_nil_brand.md §3 final line + em dash substitution | x: 12–198, y: 266–275 | Helvetica Neue Light, 11 pt, soot black | Closes manifesto unfolded; signs brand folded. |
| 6 | Colophon block | C | Printer / date / edition / batch | artifact_nil_brand_spec.md §3, §9 | x: 12–105, y: 279–289 | Courier Prime, 7 pt, all caps, +50 tracking | Four lines, 2.5 mm rhythm. [USER ACTION]. |
| 7 | Footer legal | C | §10 verbatim | artifact_nil_brand_spec.md §10 | x: 105–198, y: 285–289 | Helvetica Neue Light, 6 pt, +50 tracking, right-aligned | Opposite the colophon. |
| 8 | Score-line ticks | A / B / C | Production marks | n/a | y: 99 and 198; ticks at x: 0–3 and 207–210 | n/a | Bleed off trim. No interior dotted lines. |

Zone count: 7 build zones plus production marks.

## 3. Copy blocks

Blocks keyed by ID. Paste verbatim into the text frame at the zone in §2. Character counts include spaces. Line breaks below are advisory; the typesetting tool reflows at frame width. Manifesto body verbatim from chapter4_nil_brand.md §3, broken into six stanza blocks matching the six paragraphs of the source.

### COVER_LOGO
- Zone 3. Source: artifact_nil_brand_spec.md §4. Characters: 3. Lines: 1.

```
NIL
```

### COVER_TITLE
- Zone 4. Source: chapter4_nil_brand.md §3 manifesto heading verbatim. Characters: 22. Lines: 1.

```
A Statement on Nothing
```

### MANIFESTO_STANZA_1
- Zone 1.1. Source: §3 ¶1–2 ("Most wellness brands begin with a problem." through "packaged as a problem the customer can solve by consuming."). Characters: 478. Lines: 8.

```
Most wellness brands begin with a problem. We do not.

The wellness industry generates one trillion dollars in annual
revenue. The growth of this industry is faster than the growth of
well-being in the populations it serves. Two facts that should not
coexist. They coexist because the industry is not in the business
of producing well-being. It is in the business of producing
insufficiency, packaged as a problem the customer can solve by
consuming.
```

### MANIFESTO_STANZA_2
- Zone 1.2. Source: §3 ¶3–4 ("The mechanism is interface design." through "NIL does not enter into this contract."). Characters: 340. Lines: 6.

```
The mechanism is interface design. A score that is never quite
high enough. A streak that resets when the customer turns away. A
goal that recedes the closer the customer comes. The interface is
not a tool. It is a contract. The contract states: your adequacy
is conditional on continuing to consult this surface.

NIL does not enter into this contract.
```

### MANIFESTO_STANZA_3
- Zone 1.3. Source: §3 ¶5 ("Our product line is empty." through "It is what remains when the manufactured insufficiency is removed."). Characters: 274. Lines: 5.

```
Our product line is empty. Each box is sealed and marked with what
it does not contain. The empty box is not a joke. The empty box is
the most accurate object we know how to produce. It is what
remains when the manufactured insufficiency is removed.
```

### MANIFESTO_STANZA_4
- Zone 2.1. Source: §3 ¶6 ("Our interface is the absence of interface." through "You will find adequacy again tomorrow without us."). Characters: 487. Lines: 9.

```
Our interface is the absence of interface. We do not collect data.
We do not track. We do not personalize. We do not push
notifications. We do not optimize. We have one functional output:
a printed receipt, on request, that confirms what was already
true. You have done enough. You were already adequate. The receipt
is paper, and it fades, because the confirmation does not need to
be permanent. You will find adequacy again tomorrow without us.
```

### MANIFESTO_STANZA_5
- Zone 2.2. Source: §3 ¶7 ("NIL is not for everyone." through "made it the entire business model."). Characters: 393. Lines: 7.

```
NIL is not for everyone. NIL is for the person who has noticed
that the score is unstable on purpose. That the streak resets on
purpose. That the goal recedes on purpose. That the interface is
doing something other than helping. NIL is the brand that took
that noticing and made it the entire business model.
```

### MANIFESTO_STANZA_6
- Zone 2.3. Source: §3 ¶8–9 ("We sell nothing because nothing was needed." through "The brand is the refusal."). Characters: 393. Lines: 7.

```
We sell nothing because nothing was needed. We employ no
optimization because optimization was never the point. We
collect no data because the data was the trap. We make no claim
on your future because your present is already complete.

If this reads as a refusal, it is. If this reads as a brand, it
is. There is no contradiction. The refusal is the brand. The
brand is the refusal.
```

### CLOSING_LINE
- Zone 5. Source variants cited:
  - chapter4_nil_brand.md §3 final line: `NIL — Already enough.` (em dash form).
  - may22-master.md §3 documentary end-title: `NIL. Already enough.` (period form).
- Chosen form: `NIL. Already enough.` Substitution rationale: CLAUDE.md forbids em dashes; the period form is already canonical in may22-master.md §3 and is not invented here. Characters: 20. Lines: 1.

```
NIL. Already enough.
```

### COLOPHON_BLOCK
- Zone 6. Source: artifact_nil_brand_spec.md §3 Courier Prime row (format); §9 NIL Box back-of-lid (format precedent). Format fixed (four lines, label-value pairs, all caps). Values are [USER ACTION]; not invented here per CLAUDE.md. Lines: 4.

```
PRINTED BY: [USER ACTION]
ISSUED: [USER ACTION, DATE IN DD.MM.YYYY]
EDITION: [USER ACTION, E.G. FIRST RUN]
BATCH: [USER ACTION, E.G. 2026-A-001]
```

Batch-code format precedents already used by NIL: artifact_nil_brand_spec.md §3 ("NIL Envelope · No. 3 of 12 · 12.05.2026") and chapter4_nil_brand.md §6 ("2026-05-A-00471"). [USER ACTION: pick one format, apply consistently.]

### FOOTER_LEGAL
- Zone 7. Source: artifact_nil_brand_spec.md §10 footer line verbatim (also in §9). Characters: 57. Lines: 1.

```
Made in Italy. NIL is not a wellness product; NIL is a position.
```

## 4. Fold and bindery checklist

1. **Fonts**: Helvetica Neue Light + Regular, Courier Prime. **0.25 h.**
2. **Logotype component** reused from brand sheet. **0 h** if exists, **0.5 h** to rebuild.
3. **Manifesto body** at Zones 1 and 2. **0.75 h.**
4. **Cover panel** at Zones 3–7. **0.5 h.**
5. **Score-line ticks** at y = 99 and y = 198. **0.25 h.**
6. **Paper stock**: source silent on weight. Options: uncoated 90–120 gsm warm white offset matte; 140–170 gsm for stiffer gift-grade insert; 100 gsm riso. [USER ACTION.]
7. **Ink and finishing**: single-colour offset or riso in soot black (Process Black). Two horizontal scores plus one vertical fold at x = 105. [USER ACTION: confirm scoring on chosen stock.]
8. **Trim and bleed**: 3 mm if printer requires; 0 mm acceptable. [USER ACTION.]
9. **Proof** before run.

Designer prep: **1.75 h.** Printer correspondence: **1 h.** Target: **3 h** cuts, **5 h** full.

## 5. Production order

Build in Figma or InDesign in this order.

1. **Artboard**: A4 portrait. 12 mm side margins, 10 mm clearance around each score. Guides at y = 99 and y = 198. 4 mm baseline grid, 11 pt body leading.
2. **Variable collection**: two colour variables (`warm-white` #F8F4ED, `soot-black` #1A1A18). No cool grey. Do not import the thesis design system collection.
3. **Text styles**: reuse `nil/logotype`, `nil/display`, `nil/body`, `nil/mono` from the brand sheet, or create from artifact_nil_brand_spec.md §3. Bind to `soot-black`.
4. **Logotype** at Zone 3. Cap-height baseline at y = 235.
5. **Cover panel**: COVER_TITLE, CLOSING_LINE, COLOPHON_BLOCK, FOOTER_LEGAL.
6. **Panel A**: stanzas 1–3, 4 mm gaps. Stanza 3 ends at y ≤ 89 mm.
7. **Panel B**: stanzas 4–6, 4 mm gaps. Stanza 4 starts at y ≥ 111 mm, stanza 6 ends at y ≤ 197 mm.
8. **Score-line ticks** at y = 99 and y = 198, 3 mm, bleed off both edges.
9. **QA pass** against §6. No stanza line crosses a score. Foldout reads top-to-bottom unfolded; cover panel reads as a title page folded.
10. **Export** 300 dpi PDF (`nil-manifesto-foldout-v1.pdf`) and 72 dpi PNG into `writings/images/`. Save source alongside.
11. **Send to printer** with score positions, ink, and stock from §4 step 6.

## 6. Anti-goals

QA checklist for §5 step 9. Constraints enforced by artifact_nil_brand_spec.md §1, §3, §5, §6 and CLAUDE.md.

- No second colour. Single-colour soot black on warm white. The cool grey from §5 is not used here.
- No bold weights. Helvetica Neue Light or Regular only.
- No drop caps, ornaments, or rule lines.
- No em dashes. CLOSING_LINE uses `NIL. Already enough.`
- No exclamation marks. No question marks.
- No copy that names NIL as parody, conceptual art, critical design, or thesis project.
- No reversed logotype. Warm white background only.
- No invented colophon values. PRINTED BY, ISSUED, EDITION, BATCH stay [USER ACTION].
- No deviation from chapter4_nil_brand.md §3 manifesto body. Stanzas verbatim; line breaks in COPY blocks advisory.

## 7. Cuts ladder

If production time collapses from 5 h to 3 h, drop in this order. Each cut still ships.

1. **Drop the second fold** (vertical at x = 105). Sheet ships inside a C5 envelope folded once horizontally instead of twice into an A6-class envelope. Accordion tri-fold and reading order unchanged. Saves ~0.5 h printer correspondence.
2. **Drop the colophon (Zone 6)**. Extend FOOTER_LEGAL to span the full cover-panel width (x: 12–198). Removes the editioned-object signal; keeps the brand sign-off. Saves the colophon [USER ACTION].
3. **Floor: single-sided A4, no fold, no colophon, no foldout function.** Reflow: COVER_LOGO top-left (x: 12, y: 12, 24 pt), COVER_TITLE below (y: 28, 14 pt), stanzas as one body block (x: 12–198, y: 50–270), CLOSING_LINE (y: 278), FOOTER_LEGAL (y: 285). Still reads as the manifesto and as a NIL artifact; no longer functions as a foldout-in-box.

Floor contents: logotype, title, full six-stanza body, closing line, footer. Below this the print does not carry the manifesto.

## 8. Confirmation criteria

Document complete when:

- A designer with chapter4_nil_brand.md §3, artifact_nil_brand_spec.md §3 and §5, and Figma or InDesign access can build the foldout from §2 and §3 without further questions.
- Every text element has a COPY block (COVER_LOGO through FOOTER_LEGAL) or is marked [USER ACTION] for values the source files do not supply.
- CLOSING_LINE uses `NIL. Already enough.` with both source variants cited in §3.
- §7 reduces the build to a 3 h floor while preserving the manifesto body and the brand sign-off.
- §5 step 9 QA finds no second colour, no bold weights, no em dashes, no exclamation marks, no satire markers, and no copy that names NIL as a thesis artifact.
