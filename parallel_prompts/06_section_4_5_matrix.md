# 06 — §4.5 Reading the Artifact Against the Benchmark: matrix + outline

## Context for the fresh Claude

You are helping with an MSc Design thesis at Politecnico di Milano. Same framing as prompts 01–05 (critical design and STS).

**Before doing anything**, read these files in order:

1. `/Users/efbakir/thesis/CLAUDE.md`
2. `/Users/efbakir/.claude/projects/-Users-efbakir-thesis/memory/project_supervision_may26.md`
3. `/Users/efbakir/.claude/projects/-Users-efbakir-thesis/memory/project_benchmark_findings.md` — the 5 recurring mechanisms and shared subject model
4. `/Users/efbakir/thesis/writings/may22-master.md` §3.4.4 (5 mechanisms), §3.5.5 (reparative contract), §4.4 (full artifact description), and the §4.5 reserved block (lines around 1232–1236)
5. `/Users/efbakir/thesis/writings/artifact_permit_form_spec.md`, `chapter4_nil_brand.md`, `chapter4_refusenik.md`

## CRITICAL: outline task, not prose task

Same rule as prompt 05. The supervisor flagged second-half quality drop attributed to AI over-delegation. **You produce the matrix and outline; the user writes the prose.** Do not draft passages over 2 sentences.

## Your output

Save to:

```
/Users/efbakir/thesis/writings/outline_4_5.md
```

The output is a **comparison matrix and a structured outline** for §4.5 "Reading the Artifact Against the Benchmark." The reserved brief (lines around 1232–1236 in `may22-master.md`) states:

> *Returns to the five recurring mechanisms identified in §3.4.4 and the reparative contract identified in §3.5.5, and reads the locked artifact (Refusenik plus NIL plus the absorbed permit form) against them mechanism by mechanism. The structure will be a comparison table (benchmark mechanism → artifact response) followed by a paragraph for each non-trivial divergence. The section will close with an honest accounting of the mechanisms the artifact reproduces despite the intent to refuse them; no critical artifact escapes the dominant logic cleanly, and naming this is preferable to claiming purity. Length budget: 3-4 pages.*

The outline must contain:

1. **The comparison matrix** (Markdown table). This is the section's central figure (Figure 4.5).

| Mechanism (§3.4.4) | How Bevel / Opal / Finch instantiate it (cite §3.4.4) | Refusenik response | NIL response | Absorbed Permit response | Residual reproduction (what the artifact still inherits) |
|---|---|---|---|---|---|
| Metric compression | | | | | |
| Target-gap visibility | | | | | |
| Repair-by-reoptimization | | | | | |
| Conditional rest legitimation | | | | | |
| Structural erasure of context | | | | | |

   - Every cell must be filled with a tight phrase (≤25 words) anchored to source.
   - "Refusenik response" pulls from §4.4.1 and the storyboard.
   - "NIL response" pulls from §4.4.2 and the brand spec.
   - "Absorbed Permit response" pulls from §4.4.3 and the permit scenarios.
   - "Residual reproduction" is the section's honesty column. Each row must name at least one way the artifact still carries the dominant logic. If a row has no residual, justify why in a footnote bullet under the table.

2. **Outline of the prose paragraphs that surround the matrix** (3–5 paragraphs, one per "non-trivial divergence" per the reserved brief):
   - For each paragraph: opening claim (1 sentence), evidence anchor, theory link, closing implication.
   - No prose drafting beyond the opening claim sentence.

3. **Closing accounting paragraph outline**: per the brief, the section closes on "an honest accounting of the mechanisms the artifact reproduces." Outline this in 4–6 bullets, each naming one residual reproduction with its source in the artifact spec.

4. **Figure 4.5 build instructions** (separate from the matrix above, which is the prose-version of the same figure). Specify how Figure 4.5 should be visualized: format (matrix grid? heat map? sankey?), canvas size, type stack, color tokens. Match the visual register of `chapter3_synthesis_visuals/positioning_map.svg` for consistency.

5. **Length forecast**: estimate page count. Reserved brief specifies 3–4 pages. If your outline implies more, flag what to cut.

## Hard constraints

- **No fabricated artifact moves.** Every "Refusenik / NIL / Permit response" cell traces to an existing artifact spec passage.
- **No claim of artifact purity.** The "Residual reproduction" column is required; you cannot leave it empty unless you justify the empty cell in writing.
- **No prose drafting beyond opening-claim sentences.**
- **No UX language, no improvement register.**
- **No new mechanisms.** Only the 5 from §3.4.4.
- **No new artifact registers.** Only Refusenik, NIL, absorbed Permit.

## How to confirm you're done

- The matrix is complete (5 rows × 6 columns, every cell filled or footnoted).
- Each prose paragraph has an opening claim and a complete evidence anchor.
- The closing accounting names specific residual reproductions.
- Figure 4.5 is buildable from the spec.
- The document is NOT cut-and-pasteable as finished prose.
