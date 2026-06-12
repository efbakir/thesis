# Factsheet Image Assignments

Direct mapping: which annotated PNG goes in which §3.1-3.3 factsheet slot. The orange highlight boxes and labels are **already baked into each file** by `annotate.py` driven by `picks.json` — drop them in as-is.

All files live in [`screenshots/annotated/`](annotated/). Order shown is the recommended display sequence inside each app's screenshots block.

---

## §3.1.1 Bevel Objective Factsheet

Replaces the placeholder at [`writings/apr10_master.md:594`](../writings/apr10_master.md). Use 7 PNGs.

| # | File | What is highlighted (already drawn) | Supports paragraph in §3.1.1 |
|---|---|---|---|
| 1 | [`bevel-01-surface-promise.png`](annotated/bevel-01-surface-promise.png) | Marketing tiles: "Recovery, Fuel, Sleep, Push" verbs | Surface promise; Implied virtue |
| 2 | [`bevel-02-primary-metric.png`](annotated/bevel-02-primary-metric.png) | Single-number compression: Sleep 67%, Strain 38%, Nutrition 83 | Primary metric |
| 3 | [`bevel-03-locked-tags.png`](annotated/bevel-03-locked-tags.png) | Journal entries + Recovery score Locked tags + Sleep score Locked tags ("5 yes's and 5 no's in 90 days to unlock impact analysis") | Legibility regime; Control architecture; Assumed user deficit |
| 4 | [`bevel-04-coaching-and-calibration.png`](annotated/bevel-04-coaching-and-calibration.png) | Coaching card "keeping you within your normal range" + Target Strain Calibration "allow up to 2 weeks for the app to learn" | Reward architecture; Repair script |
| 5 | [`bevel-05-aitone-chatbot.png`](annotated/bevel-05-aitone-chatbot.png) | Chatbot VO2 Max prescription + "Cardio Load currently showing Overtraining... focus on recovery" | Repair script; Guilt trigger mechanism |
| 6 | [`bevel-06-aspirational-onboarding.png`](annotated/bevel-06-aspirational-onboarding.png) | "Go the extra mile" / "Train smarter, not harder" / "Get stronger" | Implied virtue |
| 7 | [`bevel-07-paywall.png`](annotated/bevel-07-paywall.png) | "Unlock All Historical Data" pricing column + "4.7+" / "100k+ members" social proof | Exit friction |

---

## §3.2.1 Opal Objective Factsheet

Replaces the placeholder at [`writings/apr10_master.md:674`](../writings/apr10_master.md). Use 6 PNGs.

| # | File | What is highlighted (already drawn) | Supports paragraph in §3.2.1 |
|---|---|---|---|
| 1 | [`opal-01-fight-back.png`](annotated/opal-01-fight-back.png) | "It's time to fight back" combative framing + "6 years of life reclaimed" | Surface promise; Implied virtue |
| 2 | [`opal-02-dashboard.png`](annotated/opal-02-dashboard.png) | "3h 37m" screen time figure + gem orb as focus-quality verdict | Primary metric |
| 3 | [`opal-03-focusreport-guilt.png`](annotated/opal-03-focusreport-guilt.png) | Comparative delta "X.X% higher than you declared" red bar + lifetime projection "23 years... looking down at your phone" | Post-failure behavior; Guilt trigger mechanism |
| 4 | [`opal-04-control-architecture.png`](annotated/opal-04-control-architecture.png) | App Lock "blocked at all times" + Deep Focus "maximum level of protection, you can't bypass or cancel" + Friends Screen Time leaderboard | Control architecture; Social architecture |
| 5 | [`opal-05-aspirational-block.png`](annotated/opal-05-aspirational-block.png) | "Different ways to thrive" use-cases (Family, Work, Wellbeing, Parenting) + Desktop block "Work On Success, Not Reddit" with Thoreau quote | Implied virtue; Structural erasure |
| 6 | [`opal-06-rewards-milestones.png`](annotated/opal-06-rewards-milestones.png) | "6 years+ of your life free from distractions" + FIRST GEM "enough time to avoid 600,000 advertisements" | Reward architecture |

---

## §3.3.1 Finch Objective Factsheet

Replaces the placeholder at [`writings/apr10_master.md:751`](../writings/apr10_master.md). Use 6 PNGs.

| # | File | What is highlighted (already drawn) | Supports paragraph in §3.3.1 |
|---|---|---|---|
| 1 | [`finch-01-streak-as-primary-metric.png`](annotated/finch-01-streak-as-primary-metric.png) | "1 DAY STREAK" + onboarding "How many days in a row..." | Primary metric |
| 2 | [`finch-02-virtue-and-pet-voice.png`](annotated/finch-02-virtue-and-pet-voice.png) | "Self-care means doing what you can, even when you're not feeling your best" + "Get reminders from Lee... Remember to drink water!" | Implied virtue; Control architecture; Assumed user deficit |
| 3 | [`finch-03-referral-and-quests.png`](annotated/finch-03-referral-and-quests.png) | "Love Finch? Invite your sheepss!" + Rainbow Stones + Daily Quests "Complete a goal, Practice Gratitude" | Reward architecture; Social architecture |
| 4 | [`finch-04-shop-and-event.png`](annotated/finch-04-shop-and-event.png) | Mr. Precious Shop currency-gated economy + "Poolside Pals" seasonal event | Reward architecture |
| 5 | [`finch-05-streak-settings-and-quit-warning.png`](annotated/finch-05-streak-settings-and-quit-warning.png) | Streak settings opt-out copy ("Don't find Streaks motivating?") + Quit-hatching warning "All your stones and gifts will be lost" | Post-failure behavior; Repair script; Exit friction |
| 6 | [`finch-06-account-deletion.png`](annotated/finch-06-account-deletion.png) | Account deletion routing through "I want to continue my journey" | Exit friction |

---

## §3.4 Cross-Case Synthesis

Use the existing SVG already placed in master at [`writings/apr10_master.md:886`](../writings/apr10_master.md): `images/Clustering of recurring governance mechanisms around the shared compliance loop.png`.

No new cluster boards. Reasoning in §0 of [`cluster_highlight_plan.md`](cluster_highlight_plan.md).

If a single comparative figure is wanted as a centrepiece for the §3.4.4 metric-compression paragraph, build it from these three crops only:

| App | Source | Crop | Caption |
|---|---|---|---|
| Bevel | `bevel/p-06.png` | Recovery 73% gauge or Sleep 67% / Strain 38% / Nutrition 83 trio | Body to single number |
| Opal | `opal/p-1.png` | "3h 37m" + gem orb | Attention to single number |
| Finch | `finch/p-2.png` | "1 DAY STREAK" badge | Consistency to single number |

Three screens, large numbers only, no other UI. Caption: *Metric compression across three governance domains.*

---

## How to deploy

For each app:
1. Open the relevant `[IMAGE PLACEHOLDER (in Figma...)]` block in `apr10_master.md`.
2. In Figma, lay the listed PNGs into the screenshots-block frame in the order above. Each PNG already carries its own orange highlight rectangles and labels — no further annotation work in Figma.
3. Export the composed block to `writings/images/bevel-screenshots-block.png` (and `opal-...`, `finch-...`).
4. Replace the placeholder line in `apr10_master.md` with `![caption](images/bevel-screenshots-block.png)`.

If you want to skip the Figma composition step, the 19 PNGs can be displayed individually in markdown as a single screenshots block per app — fastest path, but layout is less controlled.

---

## If a highlight is wrong or missing

The orange boxes and labels are defined in [`picks.json`](picks.json). To change a box: edit the `bbox` (fractional 0-1 coordinates) or the `label` string for that entry, then re-run `python3 annotate.py picks.json` from the `screenshots/` directory. The output PNG will be regenerated.
