# Cluster Board Highlight Plan

For the cross-app thematic boards used in **§3.4 Cross-Case Synthesis**, not the per-app factsheets in §3.1-3.3 (those are already covered by `picks.json` and `annotated/`).

Each entry below names: the screen visible on the board, the bounding box to draw (orange rectangle plus label, same style as `annotate.py`), and the exact UI copy to reproduce inside the label so the highlight is evidence-anchored.

---

## 0. Self-Check & Strategic Recommendation (added 2026-05-04)

After cross-checking each pick against the master text in [`writings/apr10_master.md`](../writings/apr10_master.md) §3.4.4, §3.4.7 and the per-app §3.1-3.3 factsheets, the boards have meaningful evidence problems and one of them is fatal: **most picks reshuffle evidence already present in the per-app factsheets and the §3.4.4 SVG, rather than adding new evidence.** The six-cluster board layout therefore does not strengthen the synthesis section; it duplicates it.

**Recommendation:** drop the six thematic boards. Use the per-app picks (`screenshots/annotated/`, 19 PNGs) inside the factsheets §3.1.1, §3.2.1, §3.3.1, and let the existing §3.4.4 SVG (`writings/images/Clustering of recurring governance mechanisms around the shared compliance loop.png`) carry the cross-app figure. The §3.4.4 prose already names each app and quotes the UI; an additional six boards adds layout, not evidence weight.

**If keeping any board, keep only METRIC COMPRESSION** as a clean three-screen comparative figure. It is the only cluster where the central claim ("all three reduce to a single number") is most legible *as* a side-by-side image. Even then, drop screen 4 (Finch streak-settings overlay) which is meta-commentary on the streak's centrality, not direct evidence of compression.

### Per-board self-check findings

| Board | Solid picks | Weak / mis-categorised picks | Missing evidence |
|---|---|---|---|
| **TARGET-GAP VISIBILITY** | #4 Opal "5.2% higher than you declared" (verbatim master text); #6 Finch "7 goals left for today" (verbatim master text) | #1, #2 Bevel — show metric and decline, not the master-cited evaluative labels ("Below target," "Within target," "sleep below baseline"); #3 Opal "23 years" — master places this under "Guilt trigger / temporal dread" (§3.2.2), not target-gap; #5 Opal "Let's recap" — mixes delta and lifetime projection in one screen | Bevel "Below target" / "Within target" verdict labels; Finch "Skipped" state |
| **ASSUMED DEFICIT** | #1 Bevel locked tags (informationally insufficient); #3 Opal Deep Focus (anti-bypass = user-as-adversary); #4 Opal Instagram block (rationed capacity) | #2 redundant with #1; #5 Finch "Most missed" — this is named-shortfall accounting, not deficit assumption | Stronger Finch deficit evidence: `finch-02-virtue-and-pet-voice.png` ("Self-care means doing what you can, even when you're not feeling your best" pre-empts user excuse) or basic-task goals (Out of Bed, Drink water) implying user can't do these alone |
| **METRIC COMPRESSION** | #1, #2, #3 — direct match to master claims for all three apps | #4 Finch streak settings — meta-acknowledgment of the streak's power, not compression evidence. Drop. | None major; this is the strongest cluster as evidence |
| **CONDITIONAL REST** | #1 Bevel "active recovery... Cardio Status currently in Overtrain"; #2 Opal "33% of waking hours" + "27% less" peer line | None mis-categorised | **Finch missing entirely.** Master claims Finch converts rest into trackable goal items (breathing exercise, nap-as-task) but no Finch screen evidences this. Per-app picks do not capture it either — needs new screenshot |
| **REPAIR SCRIPT** | #3 Opal "Restart Session" (verbatim master text) | #1, #2 Bevel chatbot — closer to behavioural prescription than the master-cited "View Recovery insights" CTA; #4 Finch egg "4 goal completions until hatch" — this is reward / progression, not repair-by-reoptimisation; #5 Finch unlink — exit friction (sunk cost), belongs to a different board | Bevel "View Recovery insights" / "View Sleep insights" CTAs; Finch "Add it back" / "Mark as complete" / "Undo complete" UI |
| **EXIT FRICTION** *(not yet built)* | All four proposed picks already exist in `annotated/` | n/a | n/a |

### Why the boards underperform

1. **Each cluster name in §3.4.4 already names its three apps and quotes the UI.** A board that shows the same evidence as a comparative collage adds layout, not argument.
2. **Per-app factsheets in §3.1.1, §3.2.1, §3.3.1 already carry the underlying screenshots.** Re-cropping into thematic boards risks the reader perceiving the same evidence twice.
3. **The §3.4.4 SVG already does the cross-app comparative work** (color-coded apps across five clusters around the central compliance loop). The boards compete with it.
4. **Several boards mix mechanisms.** TARGET-GAP includes temporal-dread evidence; REPAIR includes reward-progression and exit-friction evidence. The categories blur.
5. **Evidence gaps appear when each board is checked.** CONDITIONAL REST has no Finch screen. REPAIR SCRIPT has weak Finch evidence. ASSUMED DEFICIT has weaker Finch evidence than is available elsewhere in the picks.

### What to do instead

- **Keep:** per-app `annotated/` PNGs, dropped into §3.1.1 / §3.2.1 / §3.3.1 screenshots blocks.
- **Keep:** the existing §3.4.4 Clustering SVG as the chapter-opening synthesis figure.
- **Optionally keep:** a single METRIC COMPRESSION comparative figure (3 screens, big-number-only, drop screen 4) inserted under §3.4.4's metric-compression paragraph. Defensible because the visual *is* the evidence.
- **Drop:** the other five boards. The §3.4.4 prose with inline references to per-app screens is a stronger and less duplicative synthesis presentation.

The original board picks below are preserved as a record of what was considered. Use them only if the recommendation above is rejected.

---

## 1. TARGET-GAP VISIBILITY: The Architecture of Guilt

**Mechanism (§3.4.4):** "All three apps make the distance between actual conduct and defined targets architecturally visible." The highlight should isolate the *gap*, not the metric.

| # | Screen | Highlight | Label text (verbatim from UI) |
|---|---|---|---|
| 1 | Bevel Sleep Score 67% | The "67%" + "Normal range 43-82%" tag together (one box) | `"67%" against the "Normal range 43-82%": gap as permanent status verdict` |
| 2 | Bevel Sleep Breakdown / Trends Analysis | The full Trends Analysis table (3-day -9%, 7-day -22%, 14-day -21%, 30-day -18%, 90-day -7%) | `Quantified decline: -9% / -22% / -21% / -18% / -7% on rolling averages` |
| 3 | Opal "23 years" lifetime projection | The escalating numbers stack: "22 years / 23 years / 24 years" | `Temporal weaponisation: "23 years... looking down at your phone"` |
| 4 | Opal "5.2% higher than you declared" | The red "5h 15m This Week" pill + the grey "5h Declared during setup" tag, paired | `Self-contract delta: "Your Screen Time is 5.2% higher than you declared"` |
| 5 | Opal "Let's recap" | "-15m Avg Time Saved Per Day" with the yellow ▲5.2% chip + "3 YEARS Potential Lifetime Savings" | `Moral accounting: "-15m" framed as loss; "3 YEARS" as future debt` |
| 6 | Finch home screen | The "7 goals left for today!" header + the 0/15 adventure energy bar above it | `Persistent shortfall: "7 goals left for today" as countable debt` |

---

## 2. THE ASSUMED DEFICIT: You Cannot Be Trusted With Yourself

**Mechanism:** Across the three apps the user is variously informationally insufficient (Bevel), behaviourally untrustworthy (Opal) and motivationally inadequate (Finch). This is the §3.4.7 "Shared Subject Model" rendered as interface evidence. Note: this board substitutes for "Structural erasure of context" in the master text — flag in caption that erasure cannot be screenshot-evidenced and is documented in §3.4.4 prose instead.

| # | Screen | Highlight | Label text |
|---|---|---|---|
| 1 | Bevel Recovery score / Locked tags | Box around the unlock-rule sentence at the top of the locked list | `Data-contribution obligation: "Record at least 5 yes's and 5 no's in the last 90 days to unlock impact analysis"` |
| 2 | Bevel Sleep score / Locked tags | (Optional, redundant with #1) Box around the same locked-tag sentence | `Same gating on Sleep score: 90-day data tribute precedes analysis` |
| 3 | Opal Session Difficulty | Box around the "Deep Focus" row with its description | `Coercive containment: "Deep Focus — you can't snooze or end the session early"` |
| 4 | Opal Instagram block | Box around "Unlocks Allowed — 3 Per Day" + "For Up To 5 min" together | `Capacity allowance: 3 unlocks × 5 min — phone use granted in tiny rationed units` |
| 5 | Finch Insights / Goals | Box around "Most missed — Choose a healthy snack — 50% 1/2" | `Named-and-counted shortfall: "Most missed: Choose a healthy snack"` |

---

## 3. METRIC COMPRESSION: The Body, Attention, and Self Reduced to a Number

**Mechanism (§3.4.4):** "All three apps reduce multidimensional human experience into single-number verdicts." Highlight the dominant figure, not the whole dashboard.

| # | Screen | Highlight | Label text |
|---|---|---|---|
| 1 | Bevel Recovery dashboard | Box around the "77% Recovered" ring only; secondary box around the two metric chips ("Resting HRV 55.2 ms" + "Resting HR 62.0 bpm") | `Body to single number: "77% Recovered" overrides somatic signal` |
| 2 | Opal Today dashboard | Box around "3h 37m SCREEN TIME TODAY" + the gem orb directly above it | `Attention as figure-and-verdict: "3h 37m" with the gem as moral readout` |
| 3 | Finch streak (3 day streak!) | Box around the big "3 day streak!" badge; secondary box around "Streak Repair — 1/2 ON HAND" | `Continuity as primary metric, with a monetised repair buffer` |
| 4 | Finch streak settings overlay | Box around "Don't find Streaks motivating? You can turn them off if you want" | `Anticipated friction: the streak's centrality is admitted in the opt-out copy` |

---

## 4. CONDITIONAL REST: Rest Must Earn Its Place

**Mechanism (§3.4.4):** "Rest is not granted intrinsic value... downtime must be justified instrumentally."

| # | Screen | Highlight | Label text |
|---|---|---|---|
| 1 | Bevel Strain dashboard | Box around the coaching-card sentence "It's smart to focus on active recovery, especially with your Cardio Status currently in Overtrain..." | `Rest legible only as performance recovery: "active recovery... Cardio Status currently in Overtrain"` |
| 2 | Opal "33% of your waking hours" pie | Box around the "5h 15m per day" headline; secondary box around "27% less time on their phones last week" peer-comparison footer | `Phone time as opportunity cost ("33% of your waking hours") + peer baseline ("27% less")` |

> **Production note.** The Opal pie chart on the right currently shows a Figma/SwiftUI fallback string ("Image(provider: SwiftUI.ImageProvider...") overlapping the labels. Replace the screenshot with a clean capture before export.

---

## 5. THE REPAIR SCRIPT: Guilt Into Compliance, Never Into Questioning

**Mechanism (§3.4.4):** "All three apps respond to failure by prescribing renewed compliance rather than contextual reframing."

| # | Screen | Highlight | Label text |
|---|---|---|---|
| 1 | Bevel chatbot, HIIT/Tempo prescription | Box around the two bullet items "High-Intensity Interval Training (HIIT)" + "Tempo Runs/Threshold Training" | `Repair = behaviour list, never target review: HIIT + Tempo prescribed in response to "How do I improve my VO2 Max?"` |
| 2 | Bevel chatbot, Overtraining caveat | Box around "Since your Cardio Load is currently showing 'Overtraining'... we want to avoid pushing too hard and risking burnout" | `Even rest is recommended inside the target frame: "to avoid... risking burnout"` |
| 3 | Opal "You did it!" session complete | Box around the white "Restart Session" CTA together with "Distraction Free 10m / Intentional Use Today 0s" | `Repair = re-entry: completion screen returns directly to "Restart Session"` |
| 4 | Finch Micropet egg progress | Box around "4 goal completions until hatch!" + the green progress bar | `Repair = more compliance: the egg hatches via additional goal completions` |
| 5 | Finch unlink confirmation | Box around the modal copy "Are you sure you want to stop hatching this Micropet egg? The current goal and any progress towards hatching will be unlinked from this egg" | `Exit-as-loss: stopping requires deliberate severing; progress is unlinked, not paused` |

---

## 6. EXIT FRICTION: Your Past Is Held Hostage *(board not yet attached — proposed picks)*

**Mechanism:** Subscription gating, account-deletion warnings, sunk-cost framing. Already documented in each factsheet's "Exit friction" row. Suggested picks (already annotated under `screenshots/annotated/`):

| # | Source | Highlight already in `picks.json` | Use for |
|---|---|---|---|
| 1 | `bevel-07-paywall.png` | "Unlock All Historical Data" + pricing column | User's past gated as paid asset |
| 2 | `opal-04-control-architecture.png` | "Deep Focus: maximum level of protection, you can't bypass or cancel" | Architectural exit-blocking during sessions |
| 3 | `finch-05-streak-settings-and-quit-warning.png` | "All your stones and gifts will be lost" | Sunk cost on accumulated currency |
| 4 | `finch-06-account-deletion.png` | "I want to continue my journey" routing | Exit reframed as abandonment of self |

> **Open question.** Whether to keep this as a sixth board or fold it into the per-app exit-friction rows in the factsheets. The mechanism cuts across all three apps cleanly enough to support its own board.

---

## Cross-board production notes

1. **Annotation tooling.** Reuse `screenshots/annotate.py`. Add a second config file (e.g. `picks_clusters.json`) using the same schema as `picks.json`: each entry takes a source PNG, an output filename and one or more `bbox` rectangles in 0-1 fractional coordinates plus a label string. The script renders translucent orange rectangles with white-on-orange labels.

2. **Re-using existing crops.** Several cluster screens overlap with the per-app picks (e.g. Bevel locked tags, Opal Focus Report, Finch streak settings). When the same crop is used in both contexts, the highlight should differ: per-app picks emphasise mechanism *within* the app; cluster picks emphasise the *cross-app similarity*. Use a different label even when the bbox is the same.

3. **Where these images live in the thesis.** The §3.4.4 placeholder in `apr10_master.md:886` currently points to a single SVG ("Clustering of recurring governance mechanisms..."). Two options:
   - **(a)** Keep the SVG as the chapter-opening figure for §3.4.4 and add the five (or six) cluster boards as Figures 3.4.4.a-e *immediately after* the cluster prose, one image per cluster.
   - **(b)** Replace the SVG with a contact sheet that combines all five cluster boards.
   Option (a) is cleaner for evidence discipline because each board lives with its own prose paragraph.

4. **Naming for export.** Suggested filenames so the master `images/` folder stays sortable:
   `figure-3-4-4a-target-gap.png`, `figure-3-4-4b-assumed-deficit.png`, `figure-3-4-4c-metric-compression.png`, `figure-3-4-4d-conditional-rest.png`, `figure-3-4-4e-repair-script.png`, `figure-3-4-4f-exit-friction.png`.
