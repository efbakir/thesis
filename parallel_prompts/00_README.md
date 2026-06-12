# Parallel work prompts — May 26 to June 15, 2026

Three weeks to thesis submission. Each file in this directory is a self-contained prompt for a fresh Claude chat. The set is designed around the May 26 supervision feedback (see `/Users/efbakir/.claude/projects/-Users-efbakir-thesis/memory/project_supervision_may26.md`).

## How to use

1. Open a new Claude Code session for each prompt.
2. Copy the entire content of the prompt file into the chat.
3. The prompt tells Claude exactly which project files to read first and where to write its output.
4. Use **max mode** for the design/visual prompts (01–04) and **plan mode** for the chapter-assembly prompts (06–08).

## Order and dependencies

```
┌──────────────────────────────────────────────────────────┐
│  00_message_worksheet.md   ← YOU, by hand. Not Claude.   │
│  Output: writings/message_worksheet.md                    │
└──────────────────────────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────┐
│  Block A — Run in parallel as soon as worksheet exists   │
│  01_journey_map_governed.md                               │
│  02_journey_map_refusenik.md                              │
│  03_nil_spread_build.md                                   │
│  04_refusenik_card_apartment.md                           │
└──────────────────────────────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────┐
│  Block B — Run after Block A has produced specs          │
│  05_section_4_4_4_outline.md                              │
│  06_section_4_5_matrix.md                                 │
│  07_chapter_5_outlines.md                                 │
│  08_title_candidates.md                                   │
└──────────────────────────────────────────────────────────┘
```

## Rules that apply to every prompt

The supervisor flagged that the second half of the draft is weaker than the first and attributed it to over-delegation to AI. Every prompt in Block B enforces an **outline-only** rule: Claude produces structured outlines, evidence anchors, and tables. **You** write the prose. This protects the thesis voice in the chapters that still need writing.

Block A prompts produce **buildable specs** (Figma layout instructions, copy, type, color tokens) not abstract design concepts.

## What is deliberately not in this directory

- **No prompt to write the thesis message.** The message is the bottleneck and the supervisor was explicit: it must come from you. The worksheet (00) is the structure to find it; no Claude does it for you.
- **No prompt that asks Claude to extend Chapters 1–3.** Those chapters are written. New material there compounds the second-half-quality risk.
- **No prompt for new artifact directions.** Refusenik + NIL + absorbed Permit is locked. Adding artifact registers at week 5 is scope creep.

## What lives where after Block A

Each Block A prompt writes its output to `writings/<name>.md`. The journey-map specs go directly into Figma execution. The NIL and Refusenik specs feed your visual production.

## What lives where after Block B

Each Block B prompt writes its output as an outline file under `writings/outline_<section>.md`. You then write the prose section into `writings/may22-master.md` directly, replacing the `[SECTION TBD]` markers.

## Final week (Jun 9–15)

- Lock the title (use 08 as the seed, you make the final choice).
- Build the final presentation deck (no prompt for this yet — depends on what landed).
- Polish pass on the prose you wrote.
