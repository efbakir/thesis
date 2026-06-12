---
title: DIAG_01. The Compliance Loop. Figma build spec.
purpose: Buildable specification for the seven-step compliance loop diagram. Serves two figure slots in the master file (Figure 1.3 placeholder at line 302; the §3.4.2 structural diagram). One build, two captions.
status: buildable
slot: Ch1 Figure 1.3 (currently TBD); Ch3 §3.4.2 structural anchor
sources: may22-master.md §3.4.2 lines 880-890 (verbatim sequence); §3.4.8 guilt-as-resource passage; benchmark_visual_plan.md DIAG_01 brief
register: critical-design diagram. Refuses habit-loop, engagement-flywheel, growth-flywheel and gamification-loop registers. The loop converts variability into renewable shortfall; guilt is the governance resource that powers the cycle.
---

# DIAG_01. The Compliance Loop

## 1. Critical anchor (non-negotiable)

The diagram refuses three adjacent registers that share the loop topology but invert its claim:

- *Refuses the habit loop.* No "trigger / behavior / reward" vocabulary. No reward node. No dopamine-flywheel framing.
- *Refuses the engagement flywheel.* No momentum metaphor. No accelerating arrow weights. Reset arrow returns at the same weight as the others, making renewability structural rather than virtuous.
- *Refuses the growth loop.* No upward spiral. No outward expansion. The loop closes on itself at the same diameter.

The diagram's central interpretive claim, carried by the one accented annotation: *guilt is what the loop runs on.* The loop is not a side effect of repeated engagement. Guilt is the renewable resource the architecture extracts.

## 2. Canvas

- Format: square frame, 1200 × 1200 px at 144 DPI (Figma frame "DIAG_01").
- Bleed: none. Diagram is a thesis figure, not a print artifact.
- Print scale: prints to 200 × 200 mm on A4 portrait at ~83% scale; to 240 × 240 mm on A4 landscape at full scale.
- Safe area: 1080 × 1080 px (60 px inset).
- Background: solid warm white `#FAF6EE`.

## 3. Geometry

The loop is a single ring of seven nodes, not a flowchart.

- Ring centre: (600, 620). Vertical offset of 20 px below frame centre gives room for the caption.
- Ring radius (node centres to ring centre): 380 px.
- Node geometry: rectangle, 220 × 84 px, corner radius 4 px, soot-black 1.5 pt stroke on warm white fill. Text only inside; no icons, no glyphs.
- Node 1 placement: top of ring (12 o'clock), centred on (600, 240).
- Subsequent nodes placed clockwise at 360° / 7 = 51.43° intervals.
- Computed centres (clockwise from 12 o'clock):
  - Node 1 (12:00): (600, 240)
  - Node 2 (1:43): (897, 380)
  - Node 3 (3:26): (969, 696)
  - Node 4 (5:09): (753, 943)
  - Node 5 (6:51): (447, 943)
  - Node 6 (8:34): (231, 696)
  - Node 7 (10:17): (303, 380)
- Connectors: 1.5 pt soot-black lines with simple arrowheads (no double-stroke, no decorative caps). Connector starts and ends 6 px outside each node boundary, leaving an explicit gap that reads as discrete steps rather than continuous flow.
- All seven connectors are visually identical in weight, length proxy and arrowhead. No accelerating, no fading.

## 4. Typography (locked to page 359:3 conventions)

Type families on the canonical "claude" page (Figma file `Dz0RE2QkwilgPSBR20HV5l`) are Fraunces + IBM Plex Serif, not Helvetica Neue. All §3 benchmark diagrams must match.

- Title (above ring): Fraunces Regular, 40/48 px, tracking 0, sentence case.
- Subtitle: IBM Plex Serif Italic, 14/20 px.
- Figure label (upper right): IBM Plex Serif Regular, 11 px, tracking +12 percent, all caps, 60% opacity.
- Node label: IBM Plex Serif Regular, 13/17 px, sentence case, centred.
- Step number: IBM Plex Serif Regular, 10 px, tracking +18 percent, all caps ("STEP 01" through "STEP 07"), 55% opacity, set above the label inside the node, centred.
- Guilt annotation: IBM Plex Serif Bold Italic, 15/22 px. Single accent in the diagram.
- Caption block figure label: IBM Plex Serif Bold, 11/16 px.
- Caption body: IBM Plex Serif Regular, 11/16 px, 75% opacity.

All caps reserved for STEP numbers and the figure label. No italics anywhere except the subtitle and the guilt annotation.

## 5. Color tokens (locked to existing artifact tokens on page 359:3)

- Background: `#F8F4ED` (warm white; matches NIL spread `WARM WHITE` swatch).
- Node stroke and label: `#1A1A18` (soot black; matches NIL spread `SOOT BLACK` swatch).
- Connectors and arrowheads: `#1A1A18`.
- Guilt annotation: `#8B0000` (the same accent the artifact corpus uses for the Permit register; here it marks the moral economy the loop extracts).
- No other colors. No app-specific colors. No gradients. No drop shadows. No glow.

## 5b. Node geometry (locked from build)

- Node geometry widened from spec's 220×84 to **240×96** to accommodate node 5's longer label ("Repair script converts guilt into compliance") without aggressive wrapping. Ring radius and centre unchanged.
- Connectors: plain Figma lines, `strokeCap = "NONE"`. Arrowheads added separately as vector triangles (`M 0 0 L -11 -5 L -11 5 Z`) positioned via `relativeTransform` so the tip lands at the destination boundary. LineNode's `strokeCap = "ARROW_LINES"` puts arrows at both ends and is therefore unusable for one-direction flow; do not retry it.

## 6. Node specifications (verbatim from §3.4.2 lines 882-888)

The seven labels are derived directly from the master file's seven-step sequence. Verbatim where the master file is declarative; lightly nominalized only where the master file uses a clause ("The system defines a metric..." → "Define metric"). The diagram must not invent new mechanism names.

| # | Step label (inside node) | Source (master file line) |
|---|---|---|
| 1 | Define metric of adequate conduct | line 882 |
| 2 | Variability produces deviation | line 883 |
| 3 | Interface renders deviation as failure | line 884 |
| 4 | Failure activates guilt | line 885 |
| 5 | Repair script converts guilt into compliance | line 886 |
| 6 | Re-engagement restores moral standing | line 887 |
| 7 | Cycle resets | line 888 |

Node 4 is the loop's pivot. The accent annotation (§7 below) attaches to the connector running from Node 4 to Node 5.

## 7. The guilt annotation

One inner annotation, set inside the ring on the right-hand side near the Node 4 → Node 5 connector.

- Placement: centred at (600, 620), the ring centre. Width 360 px. Two short lines:

> *Guilt is the resource the loop extracts.*
> *Deviation is the precondition, not the failure.*

- Type: Helvetica Neue Bold Italic, 14/18 px, color `#8B0000`, centred.
- No box, no fill, no underline. Type-only annotation.
- An optional 0.5 pt hairline in `#8B0000` may underline the word *resource* if visual weight is needed. Default: no underline.

The annotation is the diagram's interpretive load. Without it the loop reads as a neutral diagram of process. With it the diagram carries the §3.4.8 claim that the loop's product is guilt, not behavior change.

## 8. Caption block

Set below the ring, left-aligned to the safe area, full safe-area width (1080 px), starting at y = 1060.

- Figure label (bold, sentence case): "Figure 1.3 / Figure 3.x. The compliance loop."
- Caption (regular): "The structural sequence shared across Bevel, Opal and Finch. Variability is rendered as deviation, deviation as legible failure, failure as guilt. The repair script converts guilt into measurable compliance and resets the cycle. The loop does not accelerate; it renews. Source: §3.4.2 lines 882-888; §3.4.8 (guilt as renewable governance resource)."

Two figure numbers because the same diagram is referenced from §1.2.x (where it appears as Figure 1.3) and from §3.4.2 (where it appears as the structural anchor for the case-by-case documentation). On final layout, pick one number per slot.

## 9. Anti-goals operationalized

Each anti-goal is a specific design move that must not appear.

| Anti-goal | Specific move forbidden |
|---|---|
| Reads as habit loop | No "trigger / behavior / reward" labels. No reward node. No dopamine vocabulary. |
| Reads as engagement flywheel | No accelerating arrow weights. No motion-blur effect. No outward spiral. |
| Reads as growth loop | No nodes outside the ring. No outward arrows. No "compound" annotation. |
| Reads as gamification | No score, no badge, no streak glyph, no progress bar inside or outside nodes. |
| Reads as journey map | No personas. No emotion arc. No "moment of truth" annotation. |
| Reads as productivity-blog infographic | No icons in nodes. No color-coded segments. No accent colors beyond the guilt annotation. |
| Reads as neutral diagram of process | The guilt annotation is non-negotiable. Without it the diagram fails its interpretive function. |

## 10. Provenance index

Every node label and every annotation traces to a specific master-file line.

| Element | Master file source |
|---|---|
| Node 1 label | `may22-master.md` line 882 |
| Node 2 label | `may22-master.md` line 883 |
| Node 3 label | `may22-master.md` line 884 |
| Node 4 label | `may22-master.md` line 885 |
| Node 5 label | `may22-master.md` line 886 |
| Node 6 label | `may22-master.md` line 887 |
| Node 7 label | `may22-master.md` line 888 |
| Guilt annotation line 1 ("resource the loop extracts") | `may22-master.md` §3.4.8; benchmark_visual_plan.md DIAG_01 brief |
| Guilt annotation line 2 ("Deviation is the precondition, not the failure") | `may22-master.md` line 320 (the "deviation generates anxiety; anxiety motivates repair" passage) and §3.4.4 target-gap-visibility cluster |
| Caption text | `may22-master.md` §3.4.2 lines 880-890 + §3.4.8 |
| Figure 1.3 placeholder it replaces | `may22-master.md` line 302 (TBD figure note) |

## 11. Build sequence (Figma steps)

1. Create frame "DIAG_01" at 1200 × 1200 px on a new page or the existing benchmark-visuals page in `Dz0RE2QkwilgPSBR20HV5l`.
2. Place background fill `#FAF6EE` on the frame.
3. Draw the ring construction circle at (600, 620), radius 380 px, 0.25 pt hairline `#CCCCCC`, hidden on export. This is the construction layer only.
4. Place Node 1 rectangle at (600, 240) anchored to its centre. Apply 220 × 84 px geometry, 4 px corner radius, soot-black 1.5 pt stroke, warm-white fill.
5. Duplicate Node 1 six times and rotate around the ring centre (600, 620) at 51.43° intervals.
6. Add STEP 01 to STEP 07 labels and step-content labels into each node per §6.
7. Draw the seven connectors clockwise. Each connector starts 6 px outside the source node boundary and ends 6 px outside the destination node boundary, along the tangent to the ring at the midpoint between the two nodes.
8. Add the guilt annotation at the ring centre per §7.
9. Add the caption block below the ring per §8.
10. Hide the construction circle layer before export.
11. Export at 2× PNG and 1× SVG to `/Users/efbakir/thesis/writings/images/`.

Estimated build time: 90 minutes for the first pass, 30 minutes for type and spacing refinement.

## 12. Cuts ladder

If time collapses, drop in this order (last first):

1. Drop STEP 01 to STEP 07 number labels inside nodes. The content labels carry the sequence; the numbers are belt-and-braces.
2. Drop the second line of the guilt annotation. The first line ("Guilt is the resource the loop extracts.") carries the interpretive load alone.
3. Drop the caption block's source citations. The figure can be sourced in the master file's surrounding paragraph instead.

Floor (must remain): seven labelled nodes in a ring at equal weight; the closed cycle visible; the guilt annotation present in some form. Cutting below this returns the diagram to a neutral process diagram, which is exactly the register §3.4.8 forbids.

## 13. What this spec does not do

This spec does not produce the Figma frame. It does not assert that the existing design system variables in `Dz0RE2QkwilgPSBR20HV5l` are populated; if they are not, the typography section §4 carries fallback values. It does not specify export sizes for inclusion in the chapter PDF; that decision is taken at the chapter layout stage. It does not select between Figure 1.3 and the §3.4.2 figure number; both are valid slots and the final number is assigned at layout.
