# 01 — Journey map: the governed subject

## Context for the fresh Claude

You are helping with an MSc Design thesis at Politecnico di Milano. The thesis investigates Bevel, Opal and Finch as governance infrastructures that operationalize productivity guilt and rest shame. Framing is critical design and STS, anchored in Bröckling (Entrepreneurial Self), Cederström and Spicer (Wellness Syndrome), Duffy (Aspirational Labor), van Dijck (Datafication).

**Before doing anything**, read these files in order:

1. `/Users/efbakir/thesis/CLAUDE.md` — analytical and writing rules, **non-negotiable**
2. `/Users/efbakir/.claude/projects/-Users-efbakir-thesis/memory/project_supervision_may26.md` — why this task exists
3. `/Users/efbakir/thesis/writings/may22-master.md` §3.4 (lines roughly 800–1050) — the cross-case synthesis, 5 recurring mechanisms, shared subject model
4. `/Users/efbakir/thesis/writings/may22-master.md` §3.5 — Subverted JTBD, reparative contract
5. `/Users/efbakir/thesis/screenshots/highlight_inventory.md` and `factsheet_image_assignments.md` — what interface evidence has already been captured

## Why this task exists

The May 26 supervisor explicitly demanded **designerly visual language**: user/interaction journey maps and conceptual maps. The current thesis has analytical diagrams (compliance loop, positioning map, comparison matrices) but no journey maps. The supervisor's exact phrasing: *"second part: tell us about kind of engagement those apps create — use visual language — that's the visual language of design."*

This is the first of two journey maps. The other (`02_journey_map_refusenik.md`) is the counter-journey. Together they bookend the chapter argument visually.

## Your output

Produce a **buildable Figma spec** for a single journey map that shows the governed subject moving through one day of compliance interactions across Bevel, Opal and Finch. Save to:

```
/Users/efbakir/thesis/writings/journey_map_governed_spec.md
```

The spec must contain:

1. **Conceptual frame** (≤200 words): what the journey map shows, anchored in §3.4.4's five mechanisms and §3.5.5's reparative contract. State which mechanism is foregrounded at each stage.

2. **Stages table** (Markdown table). Suggested column structure:

| # | Stage | Touchpoint (real interface element) | System prompt / copy | Subject's evaluative position | Affect | Mechanism (per §3.4.4) | Source evidence (screenshot ref) |
|---|---|---|---|---|---|---|---|

   - 8–12 stages across a full day (e.g. morning Bevel Readiness check → mid-morning Opal session start → midday goal-completion check on Finch → afternoon Opal block bypass attempt → evening Bevel strain review → night Finch streak protection ritual).
   - Every "Touchpoint" and "System prompt / copy" cell MUST be backed by actual interface evidence already captured. If you cannot anchor a stage to a real screenshot or known UI string, mark it `[EVIDENCE NEEDED]` and leave the cell empty. Do not invent UI strings.
   - "Mechanism" cell uses the 5-cluster vocabulary: metric compression, target-gap visibility, repair-by-reoptimization, conditional rest legitimation, structural erasure of context.

3. **Visual layout instructions** (for Figma execution): canvas size (A3 landscape suggested), grid, type stack (must match thesis Figma design system in file `Dz0RE2QkwilgPSBR20HV5l`), color tokens, swimlane structure (one lane for touchpoint, one for system voice, one for subject's affect, one for mechanism tag). Specify exact spacing and node anchoring.

4. **What this map argues** (≤150 words): the single claim the map makes when read end-to-end. This claim must be readable without the surrounding prose.

5. **Anti-goals** (bullet list): what the map must NOT do (e.g. must not show the user as victim/passive; must not include emotion icons; must not be a "user-flow" in the product-design sense; must not propose any improved alternative).

## Hard constraints

- **No fabricated UI strings.** Every copy citation must trace to a real screenshot. If the asset isn't in `screenshots/`, mark `[EVIDENCE NEEDED]` and stop.
- **No UX-improvement language.** No words like "friction," "delight," "engagement," "retention" except when quoting an app's own copy.
- **No prose drafting for §3.4 or §3.5.** This is a visual spec, not a chapter rewrite. Do not produce prose to be pasted into the chapter.
- **No invented mechanism vocabulary.** Use the 5 clusters from §3.4.4 verbatim.

## How to confirm you're done

The spec is complete when:
- A designer who has not read the thesis could build the Figma file from your document alone.
- Every UI copy cell either cites a screenshot or carries `[EVIDENCE NEEDED]`.
- The "What this map argues" passage compresses §3.4 into a single visual claim.

If you finish in under an hour, you have probably skimmed the source files. Re-read §3.4.4 and tighten the mechanism alignment.
