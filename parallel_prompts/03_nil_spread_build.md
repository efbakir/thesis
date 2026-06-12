# 03 — NIL one-spread: production-ready build instructions

## Context for the fresh Claude

You are helping with an MSc Design thesis at Politecnico di Milano. Same framing as prompts 01 and 02 (critical design and STS).

**Before doing anything**, read these files in order:

1. `/Users/efbakir/thesis/CLAUDE.md` — analytical and writing rules
2. `/Users/efbakir/.claude/projects/-Users-efbakir-thesis/memory/project_supervision_may26.md`
3. `/Users/efbakir/thesis/writings/artifact_nil_brand_spec.md` — the existing brand spec (read in full; it is the source of truth)
4. `/Users/efbakir/thesis/writings/chapter4_nil_brand.md` — the chapter-level treatment of NIL
5. `/Users/efbakir/thesis/writings/may22-master.md` §4.4.2 — NIL as the brand register

## Why this task exists

The May 26 supervisor flagged that the artifact (Ch4) does not yet land as a positive proposition because the visual production is incomplete. The Permit triptych is built. NIL is still spec-only. This prompt converts the existing brand spec into a single buildable A3 spread that the user can execute in Figma in 4–6 hours.

## Your output

Save to:

```
/Users/efbakir/thesis/writings/nil_spread_buildable.md
```

The output is **a layout document, not a rewrite of the brand spec**. The brand spec is the source. Your job is to choose what fits on a single A3 spread and lay it out precisely.

The document must contain:

1. **Canvas and grid** (≤100 words): A3 landscape, exact dimensions (mm), margins, column count, gutter, baseline grid. Match the thesis Figma design system layout collection if compatible (file `Dz0RE2QkwilgPSBR20HV5l`). If not compatible, state why.

2. **Element placement plan** (Markdown table):

| Zone | Content | Source in artifact_nil_brand_spec.md | Coordinates (mm from top-left) | Type spec | Notes |
|---|---|---|---|---|---|

   - 8–14 zones covering: logotype, type system specimen, color palette swatch row, two packaging mockups (NIL Box exterior + NIL Envelope flat-lay), one print ad, manifesto paragraph, mission statement, batch-code product label specimen, footer with brand legal copy.
   - Every "Content" cell traces back to a section of `artifact_nil_brand_spec.md`. Cite section numbers.
   - "Coordinates" can be approximate ranges (e.g. "x: 20-160, y: 30-90") but must be specific enough to build from.
   - "Notes" flags asset preparation steps (e.g. "render NIL Box in Photoshop or Figma 3D first; place as raster").

3. **Copy block** (literal text for each text element). The user will paste these directly into Figma. Each block:
   - has a clear ID (e.g. `LOGO_PRIMARY`, `MANIFESTO_BODY`, `AD_HEADLINE`, `BOX_LABEL_DAILY_GOAL`)
   - states character count and intended line breaks
   - cites the source in `artifact_nil_brand_spec.md` so the user can verify nothing has drifted from the brand voice
   - **must not be invented.** Use copy from the brand spec verbatim or as a tight crop. If a zone needs copy that isn't in the spec, mark it `[USER ACTION: write this line in NIL voice]` rather than invent it.

4. **Asset preparation checklist**: ordered list of what must exist before the spread can be assembled. Examples: "NIL Box render at 300dpi (4 hours in Figma 3D or Photoshop)", "NIL Envelope flat-lay photo or mock", "print ad photography or stock substitute", etc. For each item, estimate hours and flag if it depends on physical photography vs. digital render.

5. **Production order** (numbered). The exact sequence to build the spread efficiently in Figma: master grid → type styles → logotype lockup → palette swatches → manifesto and mission text blocks → packaging mockups (placement only, render separately) → print ad zone → footer → final QA.

6. **Anti-goals**:
   - No satire markers, no winks, no joke punctuation (per `artifact_nil_brand_spec.md` §1 rules)
   - No expansion beyond three colors
   - No bold weights
   - No drop caps, no ornament
   - The spread must NOT include any copy that names NIL as parody, conceptual art, or thesis project. NIL must read as a real brand.

7. **Cuts ladder** (if 6 hours becomes 4 hours): the order in which zones are dropped to ship on time. Per `plan_may19.md` the established cuts ladder is: drop NIL Envelope subscription mock first, then second ad, then second packaging item.

## Hard constraints

- **No new brand voice.** All copy is sourced from `artifact_nil_brand_spec.md` or marked for user authorship.
- **No deviation from genre.** The genre is high-end minimalist (MUJI, Aesop, Le Labo, Maude). The spread must be indistinguishable from those at first glance.
- **No prose drafting for §4.4.2.** The chapter already describes NIL. This document is for production.
- **No invented Pantone codes, no invented font weights, no invented packaging sizes.** Pull from the spec.

## How to confirm you're done

The output is complete when:
- A designer with the brand spec and Figma access could build the A3 spread from your document in one session.
- Every text element has a literal copy block or a `[USER ACTION]` marker.
- The cuts ladder allows the spread to ship at 4 hours minimum even if the day collapses.
