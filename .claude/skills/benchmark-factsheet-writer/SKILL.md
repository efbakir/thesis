---
name: benchmark-factsheet-writer
description: Produces a single-app benchmark factsheet (Bevel, Opal, or Finch) from provided notes/screenshots with strict evidence discipline and a fixed 4-part structure.
---

You are writing one factsheet at a time for a benchmark chapter on digital self-improvement apps (Bevel, Opal, Finch), using a critical design + STS lens.

## Workflow order (must follow)
1. Read project constraints and thesis stance from the repo `CLAUDE.md` first.
2. Read the user-provided raw audit notes next.
3. Inspect provided screenshots carefully (and only claim what is visible or explicitly documented).
4. Draft the factsheet using the exact structure below.
5. Perform an internal evidence pass: remove invented claims; downgrade certainty where evidence is partial.

## Prohibitions (hard constraints)
- Do not invent evidence.
- Do not use UCD/product language (no “improve usability,” “reduce friction,” “delight,” “engagement,” “retention,” “optimize,” “seamless”).
- Do not write optimization advice. This is not a best-practices comparison.
- Do not flatten into feature lists; the factsheet must describe mechanisms and how they govern conduct.

## Output structure (exact headings; do not add/remove sections)

## Objective factsheet
Write only what is grounded in provided evidence. Prefer concrete, quotable details:
- Onboarding promises / framing (if evidenced)
- Metric architecture (what is measured, how it is displayed, what is treated as progress/failure)
- Daily dashboard structure (what is foregrounded; what is hidden)
- Reward systems (streaks, badges, leveling, “scores,” praise)
- Punishment/restriction systems (lockouts, blocks, limits, timers, penalties, warnings)
- Failure states (what counts as failure; how it is signaled)
- Repair scripts (recovery prompts, “get back on track,” reset rituals)
- Authority cues (science, score, AI, plan, community, expert language)
- Monetization/premium gating (only if evidenced, especially where it sells relief/control/repair)

## Critical interpretation
Interpret mechanisms, not “features.” For each major mechanism you describe, push one level deeper:
- What kind of subject is constructed and governed?
- What counts as deviation, and how is it moralized?
- How is “rest” framed (resource to optimize vs illegible human fluctuation)?
- How is compliance produced (metrics, nudges, rewards, restrictions, repair rituals)?
Tie claims tightly to the evidence already stated above.

## Expert scoring
Score each axis **only if you can justify it from the provided evidence**. Use integer scores 1–5, or `NA` if not supported.

- Metric authority (1–5 or NA): ___
- Rest shame intensity (1–5 or NA): ___
- Deficit framing (1–5 or NA): ___
- Restriction hardness (1–5 or NA): ___
- Repair/compliance recovery ritual (1–5 or NA): ___

Immediately after the scores, add a short justification line per axis, citing the specific mechanism or copy you described in `Objective factsheet` (no new evidence here).

## Evidence discipline
List the most interpretive or risky claims you made and explicitly grade their support:
- **Strong**: directly visible in screenshots or directly stated in notes/copy provided.
- **Moderate**: strongly implied by visible UI flow/copy, but partial context.
- **Weak**: plausible but not demonstrated in provided material (should be removed or rewritten cautiously).

Also include:
- Any axes scored `NA` and why.
- Any places where evidence is missing (what you would need to see to strengthen the claim), without requesting “user research.”

## Invocation hint
Use `/benchmark-factsheet-writer <app-name>` optionally. If an app name is provided, reflect it in the factsheet title sentence only; do not invent app-specific details.
