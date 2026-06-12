# 07 — Chapter 5 (Discussion and Conclusion): five subsection outlines

## Context for the fresh Claude

You are helping with an MSc Design thesis at Politecnico di Milano. Same framing as prompts 01–06 (critical design and STS).

**Before doing anything**, read these files in order:

1. `/Users/efbakir/thesis/CLAUDE.md`
2. `/Users/efbakir/.claude/projects/-Users-efbakir-thesis/memory/project_supervision_may26.md` — the second-half quality drop finding applies most directly here
3. `/Users/efbakir/.claude/projects/-Users-efbakir-thesis/memory/feedback_writing_style.md`
4. `/Users/efbakir/thesis/writings/may22-master.md`:
   - §1.4 Research Questions (Chapter 5.1 returns to these)
   - §1.3 Motivation (Chapter 5.2 builds on the contributions stated here)
   - §2.2 and §2.5 (Chapter 5.3 audits what the framework misses)
   - All of Ch3 and Ch4 (Chapter 5.4 names what they open)
   - All §5.1–§5.5 reserved blocks (lines around 1284–1320), which already contain the framing and length budgets
5. `/Users/efbakir/thesis/writings/message_worksheet.md` — **only if it exists.** This file is the user's hand-written message work. If it exists, Chapter 5.5 must align with what the user articulated there. If it does not exist yet, output a warning at the top of your file noting that §5.5's outline is contingent and may need revision once the worksheet lands.

## CRITICAL: outline task, not prose task

This is the chapter where second-half quality drop is most likely. The supervisor explicitly diagnosed this. **Outline only. No prose drafting longer than 2 sentences per bullet.**

If the user ends up writing Ch5 prose from generated paragraphs, the second-half quality drop the supervisor noticed will compound. Your job is to make Ch5 *writable in a sitting* by the user, with every paragraph's claim and evidence already located.

## Your output

Save to:

```
/Users/efbakir/thesis/writings/outline_chapter_5.md
```

The output is **five outlines, one per subsection** (§5.1–§5.5), plus a one-paragraph chapter framing.

### Structure

For each of §5.1, §5.2, §5.3, §5.4, §5.5:

1. **Subsection title** (verbatim from the reserved block in `may22-master.md`)
2. **Length budget** (verbatim from the reserved block)
3. **Purpose** (one sentence, your articulation, drawing from the reserved block's framing)
4. **Argument bullets** (3–6 per subsection): each is the analytical move in one verb-led line. No adjectives.
5. **Evidence anchors**: each argument bullet cites a §, a figure, or a passage in Ch1–Ch4 that grounds it. **No external citations.** If you would need a new external source, write `[EVIDENCE GAP]` and stop.
6. **Theory link**: which framework (Bröckling, Cederström & Spicer, Duffy, van Dijck, Han) the subsection pays out, named explicitly.
7. **What this subsection must not do** (2–4 bullets): per the reserved block's anti-goals. §5.5 in particular has explicit prohibitions in its reserved block; surface them.

### Particular notes per subsection

**§5.1 Returning to the Research Questions:** Per its reserved block, this is an *audit*, not a summary. For each sub-question in §1.4, name the question, name the part of the thesis that answered it, name what the answer was in one or two sentences. The MRQ gets its own paragraph that knits the sub-answers together.

**§5.2 What the Thesis Contributes:** Three contributions per the reserved block: (1) the Critical Audit Protocol per §2.5 and §3.4, (2) the Subverted JTBD reading per §2.6 and §3.5, (3) the RtD artifact per §4.4. For each, name what is added beyond existing work in critical design and STS, with the in-thesis evidence location.

**§5.3 What the Framework Does Not See:** Five limits per the reserved block — material infrastructure, moderator labor, geographic/linguistic bias, single time slice, interface-side analysis without user-side data. For each, one or two sentences, no apologetics. Naming the limits sharpens the thesis; it does not weaken it.

**§5.4 Future Directions:** Three directions per the reserved block — extending the protocol to other categories, elaborating the artifact ecosystem, returning to the three apps in a later audit period. For each, state the direction and the new question it would answer.

**§5.5 Closing Reflection:** The reserved block names explicit prohibitions: must not call for better self-improvement applications, must not propose ethical guidelines, must not offer design principles, must not end on a recommendation that apps could be made kinder. The closing must hold the message from `message_worksheet.md` (if it exists). If the worksheet does not exist, leave §5.5 outline marked `[BLOCKED ON MESSAGE WORKSHEET]` and explain that the closing must wait for the user's worksheet to land.

## Hard constraints

- **No prose drafting longer than 2 sentences per bullet.**
- **No claims about user satisfaction, behavior change, or product improvement.**
- **No "the apps could be better if" register anywhere in the outlines.**
- **No fabricated contributions.** Only the three listed in the §5.2 reserved block.
- **No new references.** All external citations are already in the bibliography.
- **No invocation of positive case studies as counter-balance.** The April 10 supervision position holds.

## How to confirm you're done

- Each subsection outline contains: title, length budget, purpose, argument bullets with anchors, theory link, anti-goals.
- The user can write each subsection in one focused sitting from the outline.
- §5.5 either holds the message from the worksheet OR is explicitly marked as blocked on the worksheet.
- The document is NOT cut-and-pasteable as finished prose. If it is, convert to bullets.
- Total estimated page count (sum of length budgets) is 6.5–9.5 pages, matching the existing Ch5 budget.
