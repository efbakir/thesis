# The Digital Margherita

A pre-submission supervision pass for the thesis. It reads the master file and
returns the two things your supervisor reliably gives you:

1. **The obvious mistakes she catches on sight** (deterministic, mechanical).
2. **The questions she will ask in the room** (her recurring interrogation).

The point is to let the obvious catches happen here, in private, the night
before you send, instead of in front of her two weeks later. It encodes the
feedback you collected from April to May 2026, not a generic writing checker.

## Three ways to run it

**1. Say it.** In any Claude Code session in this project, type a feedback
request and the hook runs the tool and channels her:

> Okay, I want you to now get feedback

Other phrases that trigger it: *give me feedback*, *what would Margherita say*,
*channel Margherita*, *run the supervisor*, *supervisor feedback*.

**2. Slash command.** `/supervisor` runs the tool and delivers it in her voice.
Pass a path to check a different file: `/supervisor writings/other-draft.md`.

**3. Terminal.** Run it directly, no Claude needed:

```bash
python3 supervisor/supervisor.py
```

## What it reads

By default, the newest `writings/*master*.md`, which is `writings/may22-master.md`,
the exact file `build-pdf.sh` compiles into the PDF you send. Pass any path to
override.

## Options

```
python3 supervisor/supervisor.py [PATH] [options]

  --brief            verdict and blockers only
  --checks-only      only the mechanical catches (Pass 1)
  --questions-only   only the interrogation (Pass 2), no gate
  --no-color         plain text
  -h, --help         full help
```

Exit code is `1` when a critical blocker is present (unwritten sections, the
message not landing in the conclusion) and `0` otherwise, so you can use it as a
gate: `python3 supervisor/supervisor.py --brief && ./build-pdf.sh`.

## What it checks (Pass 1)

- **`[SECTION TBD]` sections** still outline-only. The first thing she sees.
- **The message** failing to land in §5.5 / the conclusion (not just the worksheet).
- **`[EVIDENCE GAP]`** open tasks, including the unverified reference list.
- **Handing your claim back to the supervision** ("the April 10 discussion named...",
  "responds to supervision pressure..."). Own it; argue it as yours.
- **Second-half evidence thinness**: interpretation with no anchor to a mechanism,
  a figure, a captured line or a citation.
- **`[FIGURE TBD]`** placeholders where the visual language is promised, not delivered.
- **Em / en dashes** that crept back after the May style sweep (AI tell + your rule).
- Advisory: bold-period run-in heads in prose, optimization-register words,
  Oxford commas.

## What it asks (Pass 2)

Her recurring interrogation, grouped by theme and reordered so the themes your
draft actually triggers come first: the message and the so-what, the positive
proposition, the visual language of design, the second half, the ending, owning
the claim, the structure of the audit, the artifact register, evidence
discipline, and the questions the panel will ask in the room.

## Sources it encodes

- `feedbacks/2026-04-10-supervision.md`, `feedbacks/2026-05-06-supervision.md`
- `writings/feedback_may26_verbatim.md`
- `writings/second_half_diagnostic.md`
- the writing and evidence-discipline rules in `CLAUDE.md`

## Turning the hook off

The natural-language trigger lives in `.claude/settings.json` under
`hooks.UserPromptSubmit`. Delete that block (or the whole file) to stop the hook
from listening on every prompt. The `/supervisor` command and the terminal
script keep working either way.
