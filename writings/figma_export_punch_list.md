# Figma Export Punch List - 2026-05-03

Use this list to bring the existing Figma diagrams into the MD-canonical workflow. Each row corresponds to an `[IMAGE PLACEHOLDER (in Figma - export to images/ as PNG): ...]` block in `apr10_master.md`.

## Workflow

For each row:
1. Open the corresponding Figma frame.
2. Select the frame.
3. Export as PNG at 2x or 3x resolution (good for retina rendering when the PDF is viewed on screen).
4. Save to `/Users/efbakir/thesis/writings/images/` with the suggested filename.
5. Tell me when done; I will swap the placeholder for `![caption](images/filename.png)` references in the master.

## Export targets (11 figures)

| # | MD line | Section | Suggested filename | Description |
|---|---|---|---|---|
| 1 | ~445 | §2.3.1 | `fig_2_3_1_three_apps_card.png` | Three-card visual: Bevel (biological) / Opal (cognitive) / Finch (behavioral) with category icons |
| 2 | ~501 | §2.5.5 | `fig_2_5_audit_protocol.png` | Critical Audit Protocol three-layer diagram |
| 3 | ~503 | §2.5.5 | `fig_2_5_factsheet_anatomy_p1.png` | Factsheet Anatomy template page 1 (Objective Factsheet layout) |
| 4 | ~505 | §2.5.5 | `fig_2_5_factsheet_anatomy_p2.png` | Factsheet Anatomy template page 2 (Critical Interpretation + Scoring) |
| 5 | ~533 | §2.6.4 | `fig_2_6_methodological_pipeline.png` | Methodological Pipeline (Phase 1 Analytical Benchmark + Phase 2 RtD Translation) |
| 6 | ~584 | §3.1.1 | `fig_3_1_bevel_screenshots.png` | Bevel screenshots block (Recovery dashboard, Sleep Score, Strain, etc.) |
| 7 | ~664 | §3.2.1 | `fig_3_2_opal_screenshots.png` | Opal screenshots block (Dashboard, Focus Report, difficulty menu, etc.) |
| 8 | ~741 | §3.3.1 | `fig_3_3_finch_screenshots.png` | Finch screenshots block (Home screen, streak, daily quests, shop, etc.) |
| 9 | ~821 | §3.4.1 | `fig_3_4_1_radar_chart.png` | Radar chart of expert scores across six governance dimensions (Bevel/Opal/Finch) |
| 10 | ~854 | §3.4.3 | `fig_3_4_3_positioning_map.png` | Governance Positioning Map (2×2: System-directed/Self-directed × Soft nudge/Hard lockout) |
| 11 | ~872 | §3.4.4 | `fig_3_4_4_clustering.png` | Clustering of recurring governance mechanisms around shared compliance loop |

## Quick-export notes

- If the Figma file lacks a clear "frame" for a placeholder, the figure may not exist there. Check before exporting; if missing, demote the placeholder to `(TBD - not yet designed)` and add to the design backlog.
- The screenshots blocks (§3.1.1, §3.2.1, §3.3.1) may be loose grids of screenshots in Figma rather than single composed frames. Either group + export as one PNG, or export as a multi-image grid that I'll embed as a block in MD.
- 2x resolution PNG is enough for Obsidian PDF export. 3x if you might typeset later in InDesign/LaTeX.
- Total time estimate: 30-45 min for all 11.

## Backlog (17 figures still TBD - not yet designed)

These do not need to be exported because they do not yet exist. They are Figma backlog items, prioritized for a design pass after the supervision meeting locks the Ch4 artifact direction.

**High priority (Ch4 framing depends on them):**
- Figure 4.1: The Brief (boxed visual)
- Figure 4.2: Refusenik concept board
- Figure 4.3: Department of Wellness Adjudication concept board
- Figure 4.4: NIL concept board
- Figure 4.5: Ecosystem map (A + B + C connections)

**Medium priority (strengthens Ch1-Ch3 communication, supervisor-flagged pacing):**
- Figure 1.1: Annotated dashboard (one app, callouts)
- Figure 1.2: Taylorist comparison (historical / modern side-by-side)
- Figure 1.3: Seven-step compliance loop diagram
- Figure 3.4: Shared subject model (four attributes radial)
- Figure 3.5: Guilt loop with commercial overlay
- Figure 3.6: Subverted JTBD inversion (conventional vs. subverted)

**Low priority (helpful but optional):**
- Figure 1.4: Research questions map (table)
- Ch4 chapter opener visual
- Figure 4.6: Comparison matrix (post artifact selection)
- Final artifact documentation (depends on §4.4.5 selection)
