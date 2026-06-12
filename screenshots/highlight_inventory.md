# Comprehensive Highlight Inventory

A candidate pool, not a final selection. For each source PNG I name every defensible highlight, where on the page it sits, the UI copy it captures, and which master-text claim it supports. Pick what you need; the bounding-box coordinates are ready to drop into [`picks.json`](picks.json).

**Coordinate convention.** Boxes are fractional `[x1, y1, x2, y2]` in 0-1 image space. (0,0) is top-left, (1,1) is bottom-right. The contact-sheet pages mostly carry 3-7 phone mockups arranged in a row or grid; the box coordinates assume the source PNG dimensions used by `annotate.py`.

**Naming.** Highlight IDs follow `app-pXX-N` where N is the index of the highlight on that page. E.g. `bevel-p03-2` is the second highlight on `bevel/p-03.png`.

---

# BEVEL

## bevel/p-01.png — "aitone" (chatbot)
Two phone mockups, side-by-side, showing a chatbot conversation about VO2 Max improvement and Cardio Load.

| ID | Location | UI copy / visual | Argument supported (master) |
|---|---|---|---|
| `bevel-p01-1` | Left phone, user message at top of conversation, bbox ≈ `[0.18, 0.20, 0.45, 0.30]` | "How do I improve my VO2 Max?" — user prompt | §3.1.1 *Repair script*: questions are answered with prescriptions, never with target review |
| `bevel-p01-2` | Left phone, response body listing HIIT and Tempo Runs as bulleted prescriptions, bbox ≈ `[0.10, 0.40, 0.50, 0.85]` | "High-Intensity Interval Training (HIIT)... Tempo Runs/Threshold Training" | §3.1.1 *Repair script*; §3.4.4 *Repair-by-reoptimisation* — repair as a behaviour list within the system's frame |
| `bevel-p01-3` | Right phone, "Consistent Aerobic Base" bullet, bbox ≈ `[0.55, 0.25, 0.92, 0.50]` | "Consistent Aerobic Base: Don't forget your longer, lower-intensity cardio sessions, like that Indoor Walk you did yesterday" | §3.1.1 *Repair script*: repair references prior tracked behaviour as evidence the system has total visibility on the user |
| `bevel-p01-4` | Right phone, Overtraining caveat lower section, bbox ≈ `[0.55, 0.55, 0.92, 0.85]` | "Since your Cardio Load is currently showing 'Overtraining' after your workout yesterday, it might be a good idea to focus on recovery... We want to avoid pushing too hard and risking burnout." | §3.1.1 *Guilt trigger mechanism*; §3.1.5 — accumulated fatigue named "Overtraining," reframed as management error |
| `bevel-p01-5` | Both phones, the bottom input field "Ask Bevel anything", bbox ≈ `[0.10, 0.92, 0.92, 0.97]` | "Ask Bevel anything" | §3.1.5 *Epistemic replacement* — the chatbot is positioned as the addressable site of expertise |

---

## bevel/p-02.png — "app 2" (data variety)
Grid of nine phone mockups showing nutrition, fitness, recovery, journal screens. Demonstrates the *legibility regime* breadth.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `bevel-p02-1` | Top-left phone, Nutrition with calorie count, bbox ≈ `[0.05, 0.05, 0.30, 0.35]` | "1,057 kcal" + macro breakdown | §3.1.1 *Legibility regime* — diet datafied to calories and macros |
| `bevel-p02-2` | Top-centre phone, Nutrition score 83, bbox ≈ `[0.35, 0.05, 0.55, 0.35]` | "83" Nutrition Score gauge | §3.1.1 *Primary metric*; §3.4.4 *Metric compression* — diet to a single number |
| `bevel-p02-3` | Middle-row third phone, Recovery dashboard with "73%", bbox ≈ `[0.40, 0.36, 0.65, 0.65]` | "73% Recovered" gauge | §3.1.1 *Primary metric*; §3.4.4 *Metric compression* |
| `bevel-p02-4` | Middle row, 24.7g screen, bbox ≈ `[0.62, 0.06, 0.85, 0.34]` | "24.7g" sugar/carb counter on diet screen | §3.1.1 *Legibility regime* — sub-metric tracking |
| `bevel-p02-5` | Bottom row, Strain dashboard, bbox ≈ `[0.36, 0.66, 0.60, 0.95]` | "38%" Strain | §3.1.1 *Primary metric* |
| `bevel-p02-6` | Bottom row, Nutrition with full macro breakdown card, bbox ≈ `[0.06, 0.66, 0.32, 0.95]` | "Avocado Toast With Fried Egg" + macros breakdown | §3.1.1 *Legibility regime* — meals datafied to component nutrients |

> *Use note:* this contact sheet is mostly redundant with `bevel-p06`. Pick one or two highlights only — best for showing the *breadth* of legibility (nutrition, sleep, strain, recovery all under one regime).

---

## bevel/p-03.png — "insights" (Journal + Locked tags)
Three phone mockups: Journal screen, Recovery score Insights, Sleep score Insights.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `bevel-p03-1` | Left phone, Journal entries list, bbox ≈ `[0.07, 0.12, 0.36, 0.92]` | Sugar / Alcohol / Caffeine / Mood / Hydration entry rows with quantities | §3.1.1 *Legibility regime* — daily-life inputs datafied through the journal |
| `bevel-p03-2` | Centre phone, header "Insights — Recovery score — An analysis of how your daily behaviors and habits affect your recovery", bbox ≈ `[0.39, 0.10, 0.65, 0.30]` | Promise of analysis | §3.1.5 *Epistemic replacement* — analysis presented as the value the user will receive |
| `bevel-p03-3` | Centre phone, Locked tags rule sentence, bbox ≈ `[0.39, 0.30, 0.65, 0.45]` | "Record at least 5 yes's and 5 no's in the last 90 days to unlock impact analysis" | §3.1.1 *Control architecture*; §3.1.2 *Assumed user deficit*; §3.1.5 *Locked Insights as data tribute* |
| `bevel-p03-4` | Centre phone, list of Hydration / Caffeine / Alcohol / Device in bed / Reading in bed with locked counts, bbox ≈ `[0.39, 0.45, 0.65, 0.92]` | Each row showing yes/no progress (1/4, 0/5, 4/0...) | §3.1.5 — visual evidence of the data-contribution accumulation interface |
| `bevel-p03-5` | Right phone, identical pattern on Sleep score, bbox ≈ `[0.68, 0.10, 0.93, 0.92]` | Same Locked tags structure on Sleep | §3.1.5 — gating is structural, applied uniformly |
| `bevel-p03-6` | All three phones together (overview crop), bbox ≈ `[0.05, 0.05, 0.95, 0.97]` | Journal → Recovery → Sleep Insights triptych | §3.1.5 — the journal *enables* the lock: user contributes data on the left to (eventually) unlock interpretation on the right |

---

## bevel/p-04.png — "promise" (onboarding aspiration)
Six mockups: onboarding toggles, sleep splash screens with progress text, dark recovery progress, "86%" recovery splash, sleep splash.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `bevel-p04-1` | Far-left phone, "Improve sleep habits" toggle list, bbox ≈ `[0.05, 0.10, 0.20, 0.70]` | Habit-improvement onboarding switches | §3.1.2 *Implied virtue* — virtue declared at onboarding before any tracking |
| `bevel-p04-2` | Second phone, similar "Improve eating habits" toggles, bbox ≈ `[0.20, 0.10, 0.35, 0.70]` | "Improve eating habits" with toggle list | §3.1.2 *Implied virtue* — domain-by-domain habit declaration |
| `bevel-p04-3` | Centre phone, dark sleep onboarding "Crafted with [pros]", bbox ≈ `[0.36, 0.10, 0.55, 0.70]` | Authority-by-affiliation claim | §3.1.5 *Metric authority* — credentialing the system |
| `bevel-p04-4` | Right-of-centre phone, dark progress with "Receive bedtime reminders", bbox ≈ `[0.55, 0.10, 0.72, 0.70]` | Notification commitment during onboarding | §3.1.1 *Control architecture* — soft governance via reminders agreed up-front |
| `bevel-p04-5` | Second-from-right phone, "86%" splash screen with "Train smarter, not harder", bbox ≈ `[0.72, 0.10, 0.86, 0.70]` | "86%" recovery splash + slogan | §3.1.2 *Implied virtue* — high recovery score as visual ideal |
| `bevel-p04-6` | Right-most phone, sleep splash, bbox ≈ `[0.86, 0.10, 1.00, 0.70]` | Sleep aspirational visual | §3.1.2 *Implied virtue* |

---

## bevel/p-05.png — "rewards" (aspirational arc + onboarding milestones)
Six mockups across two rows: dark sleep optimization screens then bright aspirational screens "Go the extra mile" / "Train smarter, not harder" / "Get stronger".

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `bevel-p05-1` | Top-left, "Avoid impacting your sleep quality", bbox ≈ `[0.07, 0.07, 0.32, 0.50]` | Pre-emptive habit warning | §3.1.2 *Guilt trigger* — pre-empt the deviation before it occurs |
| `bevel-p05-2` | Top-middle, "Optimize your wind down", bbox ≈ `[0.34, 0.07, 0.59, 0.50]` | Optimisation framing of evening routine | §3.1.2 *Implied virtue*; §3.1.5 — even rest is optimised |
| `bevel-p05-3` | Top-right, "Receive bedtime reminders" with green progress dot, bbox ≈ `[0.62, 0.07, 0.87, 0.50]` | Reminder permission granted | §3.1.1 *Control architecture* — soft governance |
| `bevel-p05-4` | Bottom-left, map and "Go the extra mile", bbox ≈ `[0.07, 0.55, 0.32, 0.95]` | Aspirational verb with run-tracker map | §3.1.2 *Implied virtue* — physical performance as virtue |
| `bevel-p05-5` | Bottom-middle, "Train smarter, not harder" with figure, bbox ≈ `[0.34, 0.55, 0.59, 0.95]` | Slogan + person silhouette | §3.1.5 *Epistemic replacement* — "smarter" delivered by the system |
| `bevel-p05-6` | Bottom-right, "Get stronger" with weightlifter, bbox ≈ `[0.62, 0.55, 0.87, 0.95]` | Aspirational verb + body | §3.1.2 *Implied virtue* |

---

## bevel/p-06.png — "score" (primary-metric grid)
Three rows of phone mockups showing the four single-number verdicts. The current picks.json highlight is one row only; this page has three.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `bevel-p06-1` | Top row, dashboard with green "73%" gauge, bbox ≈ `[0.05, 0.05, 0.97, 0.30]` | Recovery 73% + supporting cards | §3.1.1 *Primary metric* — Recovery as headline |
| `bevel-p06-2` | Middle row, Sleep score "67%" + Sleep Breakdown, bbox ≈ `[0.05, 0.36, 0.97, 0.62]` | Sleep score detail page | §3.1.1 *Primary metric*; §3.4.4 *Metric compression* — sleep as 0-100 |
| `bevel-p06-3` | Middle row right, "67%" against "Normal range 43-82%", bbox ≈ `[0.65, 0.36, 0.97, 0.62]` | Score against the normal range band | §3.4.4 *Target-gap visibility* — gap as permanent status verdict |
| `bevel-p06-4` | Bottom row, Nutrition Score 83, bbox ≈ `[0.05, 0.66, 0.97, 0.95]` | Nutrition gauge + breakdown | §3.1.1 *Primary metric* — diet as score |
| `bevel-p06-5` | Top row, Sleep 67% / Strain 38% / Nutrition 83 row of cards, bbox ≈ `[0.05, 0.36, 0.95, 0.66]` | Single-number compression triplet | §3.4.4 *Metric compression* — three domains, three numbers, one screen |

---

## bevel/p-07.png — "sleep" (legibility regime depth)
Seven phone mockups: Sleep Score 70%, sleep stages timeline, sleep needed/sleep bank, heart rate during sleep.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `bevel-p07-1` | Far-left summary card, "Recovery — 95% — Aug 24, 2024", bbox ≈ `[0.04, 0.10, 0.18, 0.60]` | Notification-style summary | §3.1.1 *Control architecture* — push surface |
| `bevel-p07-2` | Second phone, "Sleep Score" header with "70%", bbox ≈ `[0.20, 0.10, 0.35, 0.40]` | Sleep score variant | §3.1.1 *Primary metric* |
| `bevel-p07-3` | Sleep stages timeline (Light/REM/Deep), bbox ≈ `[0.20, 0.40, 0.35, 0.85]` | Sleep architecture broken into stages | §3.1.1 *Legibility regime*; §3.1.2 — sleep is not rest, it is decomposed into stages graded |
| `bevel-p07-4` | Heart rate during sleep, bbox ≈ `[0.50, 0.30, 0.65, 0.85]` | Heart rate timeline overlay | §3.1.1 *Legibility regime* — physiology decomposed during rest |
| `bevel-p07-5` | "Sleep Score Trending Down" indicator on summary card, bbox ≈ `[0.04, 0.55, 0.18, 0.65]` | Trend label on dashboard | §3.4.4 *Target-gap visibility* — direction of change made evaluative |
| `bevel-p07-6` | Far-right phones, Sleep Bank / Sleep Need cards, bbox ≈ `[0.80, 0.20, 0.97, 0.60]` | Accumulated sleep "debt" framing | §3.1.5 — sleep as accountable balance, not rest |

---

## bevel/p-08.png — "targetstrain" (coaching + calibration)
Two large phone mockups showing Strain dashboard and Target Strain Calibration explainer.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `bevel-p08-1` | Left phone, "38%" Strain ring, bbox ≈ `[0.13, 0.10, 0.49, 0.40]` | Single-number Strain | §3.1.1 *Primary metric* |
| `bevel-p08-2` | Left phone, coaching card "Efficient Morning Workout!", bbox ≈ `[0.13, 0.42, 0.49, 0.65]` | "That 45-minute Indoor Walk... bringing your Strain to 38% and keeping you within your normal range" | §3.1.1 *Reward architecture*; §3.4.4 *Target-gap visibility* — "within your normal range" as paraphrased "Within target" |
| `bevel-p08-3` | Left phone, coaching card sub-line, bbox ≈ `[0.18, 0.55, 0.45, 0.65]` | "It's smart to focus on active recovery, especially with your Cardio Status currently in Overtrain..." | §3.4.4 *Conditional rest legitimation* — rest legible only as performance recovery |
| `bevel-p08-4` | Left phone, Timeline Indoor Walk + Cooldown rows, bbox ≈ `[0.13, 0.70, 0.49, 0.95]` | Timeline of activity events | §3.1.1 *Legibility regime* — every activity logged |
| `bevel-p08-5` | Right phone, Target Strain Calibration card, bbox ≈ `[0.55, 0.50, 0.92, 0.80]` | "Your Target Strain is calculated from your recent Recoveries and Strain baseline. Please allow up to 2 weeks for the app to learn your normal pattern, then re-evaluate to adjust your target strain." | §3.1.5 *Epistemic replacement* — the system needs time to "learn" the user; user is the trainee, not the trainer |

---

## bevel/p-09.png — "upgrade1" (paywall / past as paid asset)
Three paywall variants and a Today dashboard.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `bevel-p09-1` | Left phone, "Upgrade to Bevel Pro" header + features list, bbox ≈ `[0.06, 0.05, 0.30, 0.95]` | Subscription paywall | §3.1.1 *Exit friction* |
| `bevel-p09-2` | Left phone, "Unlock All Historical Data" feature row, bbox ≈ `[0.06, 0.30, 0.30, 0.45]` | The user's past gated as a paid asset | §3.1.1 *Exit friction*; §3.1.5 — historical biometric data treated as a property the system controls |
| `bevel-p09-3` | Left phone, pricing column "Yearly $4.17/mo (save 30%) / Monthly $5.99/mo", bbox ≈ `[0.06, 0.55, 0.30, 0.85]` | Anchored discount | §3.1.1 *Exit friction* — discount-anchored pricing as conversion mechanism |
| `bevel-p09-4` | Centre phone, "Loving the app?" review pop-up overlaid on paywall, bbox ≈ `[0.31, 0.04, 0.55, 0.30]` | "4.7+" star prompt | §3.1.1 *Exit friction* — social proof solicitation embedded in conversion |
| `bevel-p09-5` | Centre phone, "Restore purchases" / "Terms of Service" / "Privacy Policy", bbox ≈ `[0.31, 0.85, 0.55, 0.95]` | Microcopy at paywall base | §3.1.1 — the only escape route is procedural |
| `bevel-p09-6` | Right phone, Today dashboard with all metrics, bbox ≈ `[0.78, 0.05, 0.97, 0.95]` | What is locked when subscription expires | §3.1.1 *Exit friction* — what is at stake on the other side of the paywall |

---

## bevel/p-10.png — "website 4" (marketing tiles)
Four marketing tiles each showing a phone mockup against lifestyle background.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `bevel-p10-1` | Far left, "Smarter Recovery" tile, bbox ≈ `[0.04, 0.05, 0.27, 0.95]` | Recovery framed as cognitive product | §3.1.2 *Implied virtue*; §3.1.5 *Epistemic replacement* |
| `bevel-p10-2` | Second tile, "Fuel That Moves You Forward" with Nutrition 93, bbox ≈ `[0.27, 0.05, 0.50, 0.95]` | Nutrition as fuel-for-output | §3.1.5 — the body as production input |
| `bevel-p10-3` | Third tile, "Dial In Your Sleep" with Sleep 75% gauge, bbox ≈ `[0.50, 0.05, 0.74, 0.95]` | Sleep as adjustable instrument | §3.1.5 |
| `bevel-p10-4` | Right tile, "Push With Purpose" with Strain ring, bbox ≈ `[0.74, 0.05, 0.97, 0.95]` | Effort moralised | §3.1.2 *Implied virtue* |
| `bevel-p10-5` | All four headline verbs together (banner crop), bbox ≈ `[0.04, 0.05, 0.97, 0.30]` | "Recovery / Fuel / Sleep / Push" performance-as-virtue lexicon | §3.1.2 *Implied virtue* — the marketing renders self-care as performance |

---

## bevel/p-11.png — "website 2" (lifestyle tiles)
Four large lifestyle tiles: Pushing limits, Fueling Tomorrow, Finding Balance, Resetting.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `bevel-p11-1` | Top-left, "Pushing limits" tile with athlete, bbox ≈ `[0.05, 0.05, 0.50, 0.50]` | Athletic body framed as Bevel subject | §3.1.2 *Implied virtue* — high-performing body |
| `bevel-p11-2` | Top-right, "Fueling Tomorrow" with vegetable plate, bbox ≈ `[0.50, 0.05, 0.95, 0.50]` | Future-oriented diet framing | §3.1.5 — preparation for future productivity |
| `bevel-p11-3` | Bottom-left, "Finding Balance" with woman drinking, bbox ≈ `[0.05, 0.50, 0.50, 0.95]` | Balance as achievable state | §3.1.2 *Implied virtue* |
| `bevel-p11-4` | Bottom-right, "Resetting" with woman in headphones, bbox ≈ `[0.50, 0.50, 0.95, 0.95]` | Even rest is a productivity reset | §3.4.4 *Conditional rest legitimation* — rest as functional reset |

---

## bevel/p-12.png — "website 3" (small tiles + Cardio Load)
Mixed grid of small marketing tiles. Most evidence-rich on this page.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `bevel-p12-1` | Top-left tile, "Identify your stress triggers", bbox ≈ `[0.05, 0.07, 0.25, 0.40]` | "Identify... triggers" — system can do what user can't | §3.1.2 *Assumed user deficit* — embodied perception is insufficient |
| `bevel-p12-2` | Top-middle tile, "Know when to push, and when to rest", bbox ≈ `[0.27, 0.07, 0.47, 0.40]` | The literal surface promise | §3.1.1 *Surface promise* — verbatim slogan |
| `bevel-p12-3` | Top-right tile, "Balance Your Cardio Load — 118 Productive", bbox ≈ `[0.50, 0.07, 0.95, 0.45]` | Cardio Load as a single Productive number | §3.1.1 *Primary metric*; §3.4.4 *Metric compression* — "Productive" applied to physiology |
| `bevel-p12-4` | Bottom-left, "Wake up feeling refreshed", bbox ≈ `[0.05, 0.50, 0.25, 0.85]` | Affective outcome promise | §3.1.2 *Implied virtue* — a felt state delivered by the system |
| `bevel-p12-5` | Bottom-middle, "Track and build healthy habits" with toggle list, bbox ≈ `[0.27, 0.50, 0.47, 0.85]` | Habit menu | §3.1.1 *Legibility regime* |
| `bevel-p12-6` | Bottom-right, "Built for Strength — 01:04:15" timer, bbox ≈ `[0.50, 0.50, 0.95, 0.95]` | Timed strength session | §3.1.1 *Control architecture* — session timer; §3.1.2 *Implied virtue* |

---

# OPAL

## opal/p-1.png — "app" (dashboard variations)
Multiple mockups: dashboard with gem, session config, leaderboard glimpse, more.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `opal-p1-1` | Top row, dashboard with "3h 37m SCREEN TIME TODAY" + gem orb, bbox ≈ `[0.27, 0.04, 0.50, 0.36]` | Single number + visual verdict | §3.2.1 *Primary metric*; §3.4.4 *Metric compression* |
| `opal-p1-2` | Same dashboard, "Focus Score 80%" cell, bbox ≈ `[0.27, 0.36, 0.45, 0.46]` | Focus quantified | §3.2.1 *Primary metric* |
| `opal-p1-3` | Same dashboard, "Block Now" green CTA, bbox ≈ `[0.27, 0.50, 0.50, 0.62]` | Persistent restriction CTA | §3.2.1 *Control architecture* |
| `opal-p1-4` | Same dashboard, hour-by-hour bar chart of usage, bbox ≈ `[0.27, 0.46, 0.50, 0.55]` | Time-of-day breakdown | §3.2.1 *Legibility regime* |
| `opal-p1-5` | Time Offline cell "10h 38m / 62% of your day", bbox ≈ `[0.27, 0.55, 0.50, 0.62]` | Offline reframed as "time of your day" earned | §3.4.4 *Conditional rest legitimation* — non-use accounted as percentage |
| `opal-p1-6` | Difficulty selector overlay (Reminder/Normal/Deep Focus) on a separate phone, bbox ≈ `[0.27, 0.65, 0.50, 0.92]` | Tier choice | §3.2.1 *Control architecture* |
| `opal-p1-7` | Watch face mockup, bbox ≈ `[0.55, 0.40, 0.70, 0.55]` | Focus mode visible on Apple Watch | §3.2.1 *Control architecture* — extends across devices |

---

## opal/p-2.png — "claim" (hero copy)
Two large text blocks: "5 to 6 hours... It's time to fight back" and "6 years of life reclaimed".

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `opal-p2-1` | Top hero block, full claim, bbox ≈ `[0.10, 0.05, 0.85, 0.32]` | "5 to 6 hours. That's the average time you'll spend on your phone today, often without realizing. It's time to fight back." | §3.2.1 *Surface promise*; §3.2.5 — combative framing |
| `opal-p2-2` | Inside the hero block, "It's time to fight back" alone, bbox ≈ `[0.32, 0.20, 0.75, 0.32]` | Imperative slogan | §3.2.5 — coercive register |
| `opal-p2-3` | Lower black panel, "Average time saved thanks to Opal — 6 years of life reclaimed", bbox ≈ `[0.45, 0.34, 0.85, 0.85]` | Lifetime savings claim | §3.2.1 *Reward architecture*; §3.4.4 *Conditional rest legitimation* — reclaimed time as moral capital |
| `opal-p2-4` | Footnote of lower panel, bbox ≈ `[0.45, 0.78, 0.85, 0.85]` | "*Calculated on the basis of daily Screen Time before and after Opal for over N=300,000" | §3.1.5 *Metric authority* — claim grounded in scale |

---

## opal/p-3.png — "focusreport" (target-gap, temporal dread, peer comparison)
Six narrow phone mockups in a row showing the Focus Report sequence.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `opal-p3-1` | First phone, weekly summary entry, bbox ≈ `[0.05, 0.05, 0.20, 0.97]` | Focus Report entry point | §3.2.1 *Post-failure behavior* |
| `opal-p3-2` | Second phone, pie chart with red overlay, bbox ≈ `[0.20, 0.05, 0.32, 0.97]` | "33% of your waking hours" pie | §3.4.4 *Conditional rest legitimation* |
| `opal-p3-3` | Third phone, red comparison bar "X.X% higher than you declared", bbox ≈ `[0.30, 0.05, 0.45, 0.97]` | Self-contract delta | §3.2.1 *Post-failure behavior*; §3.4.4 *Target-gap visibility* |
| `opal-p3-4` | Fourth phone, lifetime projection "22 / 23 / 24 years", bbox ≈ `[0.45, 0.05, 0.60, 0.97]` | Years-looking-down stack | §3.2.2 *Guilt trigger / temporal dread* |
| `opal-p3-5` | Fifth phone, "Did you know — Opal members saved 19 years yesterday", bbox ≈ `[0.55, 0.50, 0.70, 0.85]` | Peer-aggregate benchmark | §3.2.2 *Guilt trigger / peer comparison* |
| `opal-p3-6` | Sixth phone, "Let's recap" with -15m + 3 YEARS, bbox ≈ `[0.70, 0.05, 0.85, 0.97]` | Final moral accounting | §3.4.4 *Target-gap visibility*; §3.2.2 |
| `opal-p3-7` | Seventh phone, "Share this story" CTA, bbox ≈ `[0.85, 0.85, 0.97, 0.97]` | Public sharing prompt | §3.2.1 *Social architecture* — guilt loop with social distribution |

---

## opal/p-4.png — "rewards" (milestones + community)
Two rows: 6 years+ reward, FIRST GEM, community board, more.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `opal-p4-1` | Top-left, "6 years+ Opal can help you get back 6 years+ of your life free from distractions", bbox ≈ `[0.06, 0.04, 0.24, 0.52]` | Aspirational reward summary | §3.2.1 *Reward architecture*; §3.4.4 |
| `opal-p4-2` | Top-second, dashboard with "3h 37m" again, bbox ≈ `[0.24, 0.04, 0.40, 0.52]` | Dashboard reward | §3.2.1 *Primary metric* |
| `opal-p4-3` | Top-third, Let's recap card with "5 to 5h", bbox ≈ `[0.40, 0.04, 0.55, 0.52]` | Goal-setting reward narrative | §3.2.1 *Reward architecture* |
| `opal-p4-4` | Top-fourth, "This week, based on your data, Opal can help you...", bbox ≈ `[0.55, 0.04, 0.72, 0.52]` | Personalised recommendations | §3.2.1 *Repair script* |
| `opal-p4-5` | Bottom-left, Discover Board / Community Board with stats and buttons, bbox ≈ `[0.04, 0.55, 0.30, 0.95]` | Community board | §3.2.1 *Social architecture* |
| `opal-p4-6` | Bottom-middle, FIRST GEM screen with "That's enough time to avoid 600,000 advertisements", bbox ≈ `[0.55, 0.55, 0.72, 0.97]` | Gamified milestone | §3.2.1 *Reward architecture* |
| `opal-p4-7` | Bottom-right, leaderboard glance, bbox ≈ `[0.75, 0.55, 0.95, 0.95]` | Friends leaderboard | §3.2.1 *Social architecture* |

---

## opal/p-5.png — "website 1" (Use Cases + Thoreau block)
Two large web tiles.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `opal-p5-1` | Left tile, "Different ways to thrive with Opal — All / Students / Work / Wellbeing / Parents", bbox ≈ `[0.04, 0.10, 0.50, 0.92]` | Use-case taxonomy colonising life domains | §3.2.1 *Implied virtue*; §3.4.4 *Structural erasure* — every life context recast as Opal use case |
| `opal-p5-2` | Left tile, FAMILY TIME card, bbox ≈ `[0.20, 0.55, 0.32, 0.85]` | Family relabeled as Opal context | §3.2.1 — relational time domesticated by the app |
| `opal-p5-3` | Left tile, "Cooking Together" card, bbox ≈ `[0.32, 0.55, 0.48, 0.85]` | Cooking re-routed through the app | §3.2.1 |
| `opal-p5-4` | Right tile, desktop block "Work On Success, Not Reddit", bbox ≈ `[0.50, 0.10, 0.95, 0.92]` | Block screen with desktop visual + "Henry David Thoreau" attribution | §3.2.5 — Thoreau weaponised for productivity discourse |
| `opal-p5-5` | Right tile, "Diverging from YouTube!" smaller phone overlay, bbox ≈ `[0.55, 0.30, 0.65, 0.85]` | Block-screen sample copy | §3.2.5 — block screens as moral signs |

---

## opal/p-6.png — "website 3" (full feature grid)
Long tile showing six features: Block List, Whitelist, App Limits, Profile, App Lock, Focus Report, Deep Focus, Leaderboard.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `opal-p6-1` | Top-left, "Block List / Whitelist", bbox ≈ `[0.10, 0.10, 0.50, 0.30]` | Allow/deny lists | §3.2.1 *Control architecture* |
| `opal-p6-2` | Top-right, "Websites — App Limits — set daily usage limits on apps and websites", bbox ≈ `[0.50, 0.10, 0.92, 0.30]` | Time-budgeting by app | §3.2.1 *Control architecture* |
| `opal-p6-3` | Middle-left, "Profile — 3h 17m Avg Screen Time + chart", bbox ≈ `[0.10, 0.32, 0.50, 0.50]` | Personal trend dashboard | §3.2.1 *Legibility regime* |
| `opal-p6-4` | Middle-right, "Instagram — App Lock — Create semi-permanent locks on the most distracting apps, allowing limited daily access", bbox ≈ `[0.50, 0.30, 0.92, 0.55]` | Continuous app-level lock | §3.2.1 *Control architecture* |
| `opal-p6-5` | Lower-left, "Focus Report — Measure your progress... benchmark against your peers", bbox ≈ `[0.10, 0.55, 0.40, 0.72]` | Peer comparison framed as feature | §3.2.1 *Social architecture*; §3.2.2 *Guilt trigger / peer comparison* |
| `opal-p6-6` | Lower-left, "Deep Focus BETA — You can't snooze or end the session early. Need ultimate focus? Deep Focus is the maximum level of protection — you can't bypass or cancel", bbox ≈ `[0.10, 0.72, 0.40, 0.85]` | Anti-bypass copy verbatim | §3.2.1 *Control architecture*; §3.2.2 *Assumed user deficit* — verbatim "you can't bypass" |
| `opal-p6-7` | Right column, "Friends Screen Time — See which of your friends were the most focused today" with named ranking (James 21h 32m / Oliver 12h 6m / Jane 10h 6m / Steve 9h 12m / Vivek 8h 12m), bbox ≈ `[0.50, 0.55, 0.92, 0.85]` | Public leaderboard with names and exact times | §3.2.1 *Social architecture* — focus made publicly comparable virtue |

---

## opal/p-7.png — "website 2" (marketing)
Long single-column tile: "Track your focus / Set your Blocks / Open apps mindfully".

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `opal-p7-1` | Top, gem orb with "32m 3s" + "Track your focus" + "See your screen time and focus change in real time", bbox ≈ `[0.20, 0.04, 0.80, 0.35]` | Gem as ambient metric | §3.2.1 *Primary metric* |
| `opal-p7-2` | Middle, "Set your Blocks — Take control of your day by blocking the apps of your choice, whether it's on your phone or desktop", bbox ≈ `[0.20, 0.36, 0.80, 0.65]` | Cross-device control | §3.2.1 *Control architecture* |
| `opal-p7-3` | Bottom, "Open apps mindfully" with Difficulty cell, bbox ≈ `[0.20, 0.66, 0.80, 0.97]` | Friction at access | §3.2.1 *Control architecture* |

---

# FINCH

## finch/p-1.png — "app 0" (broad app overview)
Large grid of mostly home/onboarding/settings/environment screens.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `finch-p1-1` | Top-row middle, home screen with goal list and goals-left counter, bbox ≈ `[0.20, 0.05, 0.40, 0.30]` | "X goals left for today!" + goal cards | §3.3.1 *Post-failure behavior*; §3.4.4 *Target-gap visibility* — "goals left for today" verbatim |
| `finch-p1-2` | Top-right, settings screen, bbox ≈ `[0.45, 0.05, 0.65, 0.30]` | Account/settings | §3.3.1 *Control architecture* |
| `finch-p1-3` | Middle-left, pet environment with tree and decoration, bbox ≈ `[0.05, 0.32, 0.25, 0.55]` | Pet's home = user's accumulated investment | §3.3.1 *Exit friction* — sunk cost in environment |
| `finch-p1-4` | Middle-right, chest-opening screen with reveal, bbox ≈ `[0.45, 0.32, 0.65, 0.55]` | Reward reveal | §3.3.1 *Reward architecture* |
| `finch-p1-5` | Bottom-row, basic-task goals (Out of Bed / Drink water / Wash my face) with checks, bbox ≈ `[0.05, 0.60, 0.25, 0.95]` | Elemental tasks tracked | §3.3.1 *Assumed user deficit* — basic self-care framed as needing scaffolding |
| `finch-p1-6` | Bottom-middle, mood reflection / journaling, bbox ≈ `[0.30, 0.60, 0.55, 0.95]` | Mood logged daily | §3.3.1 *Legibility regime* |

---

## finch/p-2.png — "app 1" (streak commitment + onboarding upsell)
Multiple key screens including streak slider and Plus paywall during hatching narrative.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `finch-p2-1` | First mockup, "Let's learn a bit about you!", bbox ≈ `[0.04, 0.10, 0.10, 0.85]` | Onboarding quiz framing | §3.3.1 *Surface promise* |
| `finch-p2-2` | Second mockup, "Some core criteria are: [list]", bbox ≈ `[0.10, 0.10, 0.18, 0.85]` | Self-categorisation | §3.3.1 *Legibility regime* |
| `finch-p2-3` | Third mockup, "But we'd love for you to try Finch Plus for 7 days free first", bbox ≈ `[0.18, 0.10, 0.28, 0.85]` | Paywall presented during the bonding sequence | §3.3.1 *Exit friction*; §3.3.5 — subscription pitched while user is being relationally bonded |
| `finch-p2-4` | "Welcome to Finch — Baby just hatched!", bbox ≈ `[0.28, 0.10, 0.38, 0.85]` | Birth metaphor | §3.3.5 — care relationship inaugurated |
| `finch-p2-5` | "Happy Easter!" event upsell, bbox ≈ `[0.38, 0.10, 0.48, 0.85]` | Seasonal event during onboarding | §3.3.1 *Reward architecture* |
| `finch-p2-6` | "1 DAY STREAK" badge screen, bbox ≈ `[0.42, 0.05, 0.52, 0.97]` | Streak as primary metric | §3.3.1 *Primary metric*; §3.4.4 *Metric compression* |
| `finch-p2-7` | "How many days in a row will you take care of Lee?" slider, bbox ≈ `[0.62, 0.05, 0.72, 0.97]` | Continuity commitment before any task | §3.3.1 *Primary metric*; §3.3.5 — moral promise pre-task |
| `finch-p2-8` | Same slider with "How many days in a row will you take care of yourself?" variant, bbox ≈ `[0.72, 0.05, 0.82, 0.97]` | Streak framed as self-care duty | §3.3.5 *Wellness Syndrome* |
| `finch-p2-9` | "Lee widget" home-screen widget callout, bbox ≈ `[0.82, 0.05, 0.97, 0.97]` | Widget extending app surface to home screen | §3.3.1 *Control architecture* — widget as ambient governance surface |

---

## finch/p-3.png — "app 2" (hatching → naming → virtue copy)
Egg-hatching journey with key copy.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `finch-p3-1` | First mockup, "Finch — Your new self-care best friend", bbox ≈ `[0.13, 0.10, 0.20, 0.85]` | Surface promise verbatim | §3.3.1 *Surface promise* |
| `finch-p3-2` | "Choose your Finch Egg!" + selectable egg variants, bbox ≈ `[0.21, 0.10, 0.34, 0.85]` | Pet selected by user — co-construction | §3.3.5 — user authors their own dependency |
| `finch-p3-3` | Hatching animation egg, bbox ≈ `[0.34, 0.10, 0.43, 0.85]` | Birth event | §3.3.5 |
| `finch-p3-4` | "You hatched a birb!" splash, bbox ≈ `[0.43, 0.10, 0.50, 0.85]` | User credited as creator | §3.3.5 |
| `finch-p3-5` | "Cheep cheep, thanks for hatching me. If my name is Lee, what's your name?" pet greeting, bbox ≈ `[0.55, 0.10, 0.65, 0.85]` | Bird names user back | §3.3.5 — relational symmetry constructed |
| `finch-p3-6` | "Self-care means doing what you can, even when you're not feeling your best" speech bubble, bbox ≈ `[0.65, 0.10, 0.78, 0.85]` | Pre-empt-excuse copy verbatim | §3.3.2 *Guilt trigger*; §3.3.5 — virtue defined as action despite adversity |
| `finch-p3-7` | "Now, when you take care of yourself, you take care of me, too! Let's do it together, always!" with crystal/Resilience icon, bbox ≈ `[0.78, 0.10, 0.88, 0.85]` | Self-care as care-of-other | §3.3.5 — Wellness Syndrome operationalised through pet metaphor |
| `finch-p3-8` | "Get reminders from Lee — Remember to drink water!" + notifications toggle, bbox ≈ `[0.85, 0.10, 0.97, 0.97]` | Notification permission via pet voice | §3.3.1 *Control architecture* — relational nudge channel |

---

## finch/p-4.png — "app 3" (pronoun / name / trait choices)
Pet personalisation flow.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `finch-p4-1` | "You hatched a birb!" splash, bbox ≈ `[0.05, 0.15, 0.18, 0.95]` | Repeated birth moment | §3.3.5 |
| `finch-p4-2` | "Your birb's pronouns" with he/him / she/her / they/them options, bbox ≈ `[0.18, 0.15, 0.36, 0.95]` | User picks pet pronouns | §3.3.5 — care relationship gendered by user |
| `finch-p4-3` | Naming screen "What do you want to name your baby birb?" with shuffle and Tiger / Lee suggestion, bbox ≈ `[0.42, 0.15, 0.65, 0.95]` | Pet named by user | §3.3.5 — user authors the dependency they will be obligated to |
| `finch-p4-4` | "Choose a trait for Lee — Lee cares about... — Resilience / Security / Logic" with selection, bbox ≈ `[0.66, 0.15, 0.85, 0.95]` | Trait selection | §3.3.5 — care personality projected onto user input |
| `finch-p4-5` | Final greeting "Cheep cheep, thanks for hatching me. If my name is Lee, what's your name?", bbox ≈ `[0.85, 0.15, 0.97, 0.95]` | Symmetry: pet asks user's name | §3.3.5 |
| `finch-p4-6` | All choice screens together (sequence crop), bbox ≈ `[0.18, 0.15, 0.85, 0.95]` | The full personalisation funnel | §3.3.5 — onboarding constructs the dependent before the user has performed any task |

---

## finch/p-5.png — "app 4" (mood + quests)
Mood check-in and quest screens.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `finch-p5-1` | Top-left grid, mood check-in screen with face options, bbox ≈ `[0.05, 0.05, 0.30, 0.45]` | Mood logged on a scale | §3.3.1 *Legibility regime* — affective state datafied |
| `finch-p5-2` | Top-middle, mood breakdown calendar, bbox ≈ `[0.32, 0.05, 0.55, 0.45]` | Mood calendar | §3.3.1 *Legibility regime* |
| `finch-p5-3` | Top-right, energy adventure with goal completion progress bar, bbox ≈ `[0.55, 0.05, 0.95, 0.45]` | Adventure progression | §3.3.1 *Reward architecture* |
| `finch-p5-4` | Bottom-left, green quest screen, bbox ≈ `[0.05, 0.55, 0.30, 0.95]` | Quest UI | §3.3.1 *Reward architecture* |
| `finch-p5-5` | Bottom-middle, more quest variants, bbox ≈ `[0.32, 0.55, 0.65, 0.95]` | Quest variation | §3.3.1 *Reward architecture* — operant reinforcement schedule |
| `finch-p5-6` | Bottom-right, settings affecting quest behaviour, bbox ≈ `[0.65, 0.55, 0.95, 0.95]` | Quest configuration | §3.3.1 *Control architecture* |

---

## finch/p-6.png — "failure" (post-miss states)
Pet-care states after non-completion.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `finch-p6-1` | Top-left, pet detail menu open, bbox ≈ `[0.05, 0.05, 0.20, 0.45]` | Pet inspection | §3.3.5 — relational metaphor |
| `finch-p6-2` | Top-middle, "Stop hatching?" warning sequence, bbox ≈ `[0.30, 0.05, 0.55, 0.45]` | Quit-hatching guard | §3.3.1 *Exit friction*; §3.3.1 *Repair script* |
| `finch-p6-3` | Top-right, dimmed dark screens (energy depletion or paused state), bbox ≈ `[0.55, 0.05, 0.80, 0.45]` | Implied energy fall | §3.3.2 *Guilt trigger* — relational neglect made visible |
| `finch-p6-4` | Bottom-row, green tree environment with full pet, bbox ≈ `[0.05, 0.55, 0.20, 0.95]` | Healthy state baseline | §3.3.1 *Reward architecture* |
| `finch-p6-5` | Bottom-middle, "Sad!" or similar low-state screen, bbox ≈ `[0.32, 0.55, 0.55, 0.95]` | Emotional pet state cue | §3.3.2 *Guilt trigger* — relational |

> *Use note:* the master flags the pet-energy depletion mechanic as evidence-soft (§3.3.2 USER ACTION marker). This contact sheet is the closest documented evidence; treat it as supporting rather than definitive.

---

## finch/p-7.png — "failure 2" (streak repair, settings, hatch unlink, insights)
The most evidence-rich Finch contact sheet.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `finch-p7-1` | Top-left, orange "✓ 3 day streak!" badge, bbox ≈ `[0.18, 0.05, 0.30, 0.40]` | Streak primary metric | §3.3.1 *Primary metric*; §3.4.4 *Metric compression* |
| `finch-p7-2` | Top-left, Streak Repair card with "1/2 ON HAND" + "Start 3 more adventures to earn a Repair", bbox ≈ `[0.18, 0.42, 0.30, 0.65]` | Monetised streak buffer | §3.3.1 *Reward architecture*; §3.3.1 *Post-failure behavior* — failure is recoverable, but only with limited inventory |
| `finch-p7-3` | Top-middle, settings overlay "Don't find Streaks motivating? You can turn them off if you want", bbox ≈ `[0.39, 0.05, 0.65, 0.55]` | Anticipated friction admitted | §3.3.1 *Repair script*; §3.3.5 — opt-out exists *because* the streak is intense |
| `finch-p7-4` | Same overlay, Pause mode toggle row, bbox ≈ `[0.39, 0.30, 0.65, 0.40]` | Pause without loss | §3.3.1 *Repair script* — failure domesticated as recoverable |
| `finch-p7-5` | Same overlay, "Adjust day boundary — New day starts at 4:00am", bbox ≈ `[0.39, 0.42, 0.65, 0.55]` | Day boundary configurable | §3.3.1 — granular control to keep the user inside the loop |
| `finch-p7-6` | Bottom-middle, "Micropet egg" green progress bar with "4 goal completions until hatch", bbox ≈ `[0.20, 0.55, 0.50, 0.97]` | Hatching as reward | §3.3.1 *Reward architecture*; §3.3.1 *Repair script* — egg-hatching as renewed-compliance instrument |
| `finch-p7-7` | Bottom-middle, "Do one thing that makes me happy" daily goal card, bbox ≈ `[0.30, 0.70, 0.42, 0.85]` | Vague goal as completion trigger | §3.3.1 *Legibility regime* — even unstructured warmth datafied |
| `finch-p7-8` | Bottom-right, unlink confirmation modal "Are you sure you want to stop hatching this Micropet egg? The current goal and any progress towards hatching will be unlinked from this egg", bbox ≈ `[0.50, 0.55, 0.80, 0.97]` | Sunk-cost severance dialog | §3.3.1 *Exit friction*; §3.3.5 — leaving requires deliberate severing |
| `finch-p7-9` | Bottom-right, "Unlink and stop hatching this egg" red CTA, bbox ≈ `[0.50, 0.85, 0.80, 0.92]` | Destructive action affirmation | §3.3.1 *Exit friction* |
| `finch-p7-10` | Right-side mini panel, Insights with Mood calendar + Goals "21 completed" / "Most missed: Choose a healthy snack 50%", bbox ≈ `[0.80, 0.55, 0.97, 0.97]` | Past compliance accounted | §3.3.1 *Legibility regime*; §3.4.4 *Target-gap visibility* — "Most missed" |

---

## finch/p-8.png — "rewards 1" (referral economy + daily quests)
Yellow referral screens and orange daily-quest screens.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `finch-p8-1` | Top-left, "Love Finch? Invite your sheepss!" referral landing, bbox ≈ `[0.05, 0.05, 0.30, 0.50]` | Referral framing | §3.3.1 *Social architecture*; §3.3.1 *Reward architecture* |
| `finch-p8-2` | Top-left, reward list (200 Rainbow Stones, Bear Reward, Crystal for Lee, etc.), bbox ≈ `[0.07, 0.20, 0.30, 0.50]` | Itemised referral rewards | §3.3.1 *Reward architecture* — extrinsic conditioning 5/5 |
| `finch-p8-3` | Top-middle, "Thank you for inviting a friend to join Finch!" reveal, bbox ≈ `[0.32, 0.05, 0.50, 0.50]` | Reward fulfilment | §3.3.1 *Reward architecture* |
| `finch-p8-4` | Bottom-row, "Add 8 New Quests" / "Yay!" daily quest entry, bbox ≈ `[0.05, 0.55, 0.30, 0.95]` | Quest renewal | §3.3.1 *Reward architecture* — operant schedule |
| `finch-p8-5` | Bottom-row, daily quest list "Complete a goal / Practice an affirmation / Repeat an affirmation 3 times / Practice gratitude", bbox ≈ `[0.30, 0.55, 0.65, 0.95]` | Quest content | §3.3.1 *Reward architecture* — affirmation/gratitude as quest |
| `finch-p8-6` | Bottom-right, daily quest with reward attached, bbox ≈ `[0.65, 0.55, 0.95, 0.95]` | Quest reward link | §3.3.1 |

---

## finch/p-9.png — "rewards 2" (shop, scarcity, age-gating, Poolside event)
Mr. Precious Shop, Birb List, Poolside Pals.

| ID | Location | UI copy / visual | Argument supported |
|---|---|---|---|
| `finch-p9-1` | Top-row, Mr. Precious Shop with currency-gated cosmetics, bbox ≈ `[0.05, 0.05, 0.25, 0.50]` | Cosmetics economy | §3.3.1 *Reward architecture* |
| `finch-p9-2` | Top-row, "Shop opens in 2 days" countdown, bbox ≈ `[0.27, 0.05, 0.45, 0.50]` | Limited-availability scarcity | §3.3.1 *Reward architecture* — variable-ratio reinforcement |
| `finch-p9-3` | Top-row, age-gating "needs to be a toddler to unlock", bbox ≈ `[0.45, 0.05, 0.60, 0.50]` | Pet-growth as gating | §3.3.1 *Control architecture*; §3.3.5 — developmental authority |
| `finch-p9-4` | Bottom-left, Birb List collection screen, bbox ≈ `[0.05, 0.55, 0.30, 0.95]` | Collectible pets | §3.3.1 *Reward architecture* |
| `finch-p9-5` | Bottom-middle, Poolside Pals seasonal event hub, bbox ≈ `[0.62, 0.50, 0.97, 0.97]` | Time-limited content drop | §3.3.1 *Reward architecture* |
| `finch-p9-6` | Bottom-right, currency lifetime balance "234,075", bbox ≈ `[0.40, 0.85, 0.55, 0.95]` | Sunk-cost balance | §3.3.1 *Exit friction* — quitting forfeits accumulated currency |

---

# How to use this inventory

1. **Pick highlights you want.** Each `bbox` is ready to drop into [`picks.json`](picks.json) under a `boxes` array.
2. **Edit `picks.json`** to add the new bbox entries, or write a `picks_v2.json` and run `python3 annotate.py picks_v2.json` from the `screenshots/` directory.
3. **Use the "Argument supported" column to draft figure captions and adjacent prose.** Captions in the master should stay short; the longer argument text is for your reference.
4. **Cross-reference the master.** Every "Argument supported" entry points to a §-numbered section so you can place each picked figure next to the relevant prose.

## Coverage gaps still worth chasing

- **Bevel "Below target" / "Within target" verbatim labels.** The master cites these in §3.1.1 but no captured screen shows the literal label. The closest is `bevel-p08` "keeping you within your normal range." If a captured Bevel build has a screen with the literal "Below target" text, capture it.
- **Finch "Add it back" / "Mark as complete" / "Undo complete" UI.** Master-cited repair vocabulary not visible in any current capture. Worth capturing.
- **Finch energy-depletion progression.** Master flags this as evidence-soft. `finch-p6` is the closest documented state but a multi-day-no-completion sequence is not captured.
- **Opal "Restart Session" mid-failure CTA.** Captured in `opal-p1` peripherally; a clean post-failure capture would strengthen the claim.
- **Bevel "sleep below baseline" verbatim label.** Cited in §3.1.1 UI copy list but no screen shows it explicitly.
