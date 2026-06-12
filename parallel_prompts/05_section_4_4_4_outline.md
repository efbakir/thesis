# 05 — §4.4.4 The Ecosystem at Full Depth: outline + evidence anchors

## Context for the fresh Claude

You are helping with an MSc Design thesis at Politecnico di Milano. Same framing as prompts 01–04 (critical design and STS).

**Before doing anything**, read these files in order:

1. `/Users/efbakir/thesis/CLAUDE.md` — pay particular attention to the writing rules: no UX language, evidence-first, exact UI copy citations, no em dashes, no Oxford commas
2. `/Users/efbakir/.claude/projects/-Users-efbakir-thesis/memory/project_supervision_may26.md` — note specifically the **second-half quality drop** finding. This prompt enforces the response to that finding.
3. `/Users/efbakir/.claude/projects/-Users-efbakir-thesis/memory/feedback_writing_style.md` — the user's writing style preferences
4. `/Users/efbakir/thesis/writings/may22-master.md` §4.4.1, §4.4.2, §4.4.3 in full (the existing artifact prose), and the SECTION TBD block at §4.4.4 (lines around 1220–1226) that states what this section is reserved for
5. `/Users/efbakir/thesis/writings/artifact_nil_brand_spec.md`, `artifact_permit_form_spec.md`, `chapter4_refusenik.md`, `chapter4_nil_brand.md` — the source material for full-depth documentation

## CRITICAL: this is an outline task, not a prose task

The supervisor noticed that the second half of the May 22 draft is weaker than the first half. The cause she suggested: too much AI delegation. The response: **you produce a structured outline, not finished prose.** The user will write the prose section by hand from your outline. Do not draft passages of more than 2 sentences. Do not paste model-generated paragraphs into the master MD. Do not let your output be cut-and-pasteable as final prose.

If you find yourself writing complete paragraphs, stop and convert them into bullet outlines with evidence anchors.

## Your output

Save to:

```
/Users/efbakir/thesis/writings/outline_4_4_4.md
```

The output is a **detailed outline plus evidence anchors plus figure plan** for §4.4.4 "The Ecosystem at Full Depth." The section's reserved brief (lines 1222–1226 of `may22-master.md`) states:

> *The direction is locked as the Refusenik (persona register) and NIL (brand register), with the unfilled "Application for Daily Rest Permit" absorbed into the apartment installation. This subsection will document the artifact at full depth: form and medium across the two registers, the three to five core design moves of each, what each shows the user, what each deliberately withholds, the design rationale developed during construction and the connections between the two registers. Length budget: 4-6 pages.*

The outline must contain:

1. **Section architecture** (numbered subheads with one-sentence purpose statements):
   - Suggested: §4.4.4.1 Form and medium across both registers; §4.4.4.2 The Refusenik at full depth; §4.4.4.3 NIL at full depth; §4.4.4.4 The connections; §4.4.4.5 What construction revealed
   - Adjust if a different architecture fits better; justify each change.

2. **For each subhead**, produce a bullet outline with:
   - **Argument bullets** (3–6 per subhead): the analytical move in one line each. Verb-led, no adjectives.
   - **Evidence anchors** (citations to existing thesis material): each argument bullet must point to a §, a screenshot, or a passage in a `writings/artifact_*.md` file that grounds it.
   - **Theory link** (1 per subhead): which framework (Bröckling, Cederström & Spicer, Duffy, van Dijck, Han) the subhead pays out, with exact phrasing of the link.
   - **Figure cues** (where applicable): if a subhead is best served by a figure rather than prose, name the figure and what it should show.

3. **The three to five core design moves of each register** (Refusenik and NIL), per the reserved brief. For each move:
   - The move stated in one sentence (you may draft this single sentence, since it functions as a heading)
   - What it shows the user
   - What it withholds
   - Source in the artifact specs

4. **Connections matrix** (table): how the Refusenik register and the NIL register link in the ecosystem. Suggested columns: Connection point, Refusenik instantiation, NIL instantiation, What the link does analytically.

5. **What construction revealed** (bullet outline only): findings from making, anchored in production decisions documented in `writings/process_note_2026-05-22.md` and the existing §4.6.1 prose. Do NOT duplicate §4.6.1 prose; this subsection extends it.

6. **Figure budget for §4.4.4**: list the 3–5 figures this section needs (in addition to existing Figure 4.2 and 4.3). For each: title, format, source assets needed, status (existing / TBD).

7. **Length forecast**: estimate the page count this outline expands into in the user's writing. The reserved brief specifies 4–6 pages. If your outline implies more than 6 pages, flag which subheads should be cut.

## Hard constraints

- **No prose drafting longer than 2 sentences anywhere in the document.** Every analytical move is a bullet.
- **No invented evidence.** Every bullet anchors to existing thesis material. If you would need a citation that doesn't exist, write `[EVIDENCE GAP: ...]` and stop.
- **No UX language.** No "engagement," "friction," "delight," "user need," "pain point."
- **No suggestion that the artifact is a better solution or improved alternative.** It is a refusal, not a product.
- **No softening of the analytical frame.** This section's tone matches §4.4.1 and §4.4.2.
- **No new artifact registers.** The locked direction is Refusenik + NIL + absorbed Permit. Do not propose a Department register or a new third pole.

## How to confirm you're done

- The user can sit down and write the 4–6 page section directly from your outline, paragraph by paragraph, in one or two writing sessions.
- Every claim the section will make has an evidence anchor already named.
- The outline is structurally complete: no subsection is "TBD" or hand-wavy.
- The document does not contain finished prose. If it could be pasted into the master MD as-is, it is wrong — convert to bullets.
