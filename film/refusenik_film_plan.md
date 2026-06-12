# The Refusenik — film plan (R1)

A slow-cinema documentary of one ordinary day. The grammar of wellness lifestyle film is kept; the transformation is withheld. Nothing is measured, nothing is fixed, the day simply passes and the subject is adequate throughout.

## Format

- 1920 × 1080, 25 fps. Target run ~1:30 to 1:45.
- Silent for v1 (title cards carry the voice). SFX / ambient bed can be added later.
- Frames play in storyboard order, 1 → 32. Title cards punctuate, sparingly.
- Type: Fraunces (cards), the brand display face. Paper ground #FBFAF7, ink #1A1A18. No accent.

## Two-stage build

1. **Animatic (now):** the 32 stills with slow push-ins and the title cards, assembled by ffmpeg. This is the timed cut. It is also the fallback film if clips are not ready by June 15.
2. **Clip swap (you):** generate a motion clip per shot in your image-to-video tool, then I replace each still-segment with its clip at the same in/out point. The animatic is the edit lock; clips drop into it.

## Title-card script (sparse, the R4 voice)

| # | After frame | Text (Fraunces, centered, paper ground) | Hold |
|---|---|---|---|
| Open | before 1 | *(no card; open on the window, let it breathe)* | — |
| A | 4 | I slept well. I did not check by how much. | 4.0s |
| B | 12 | Nothing here is being measured. | 4.0s |
| C | 20 | I am tired. I require no further reason. | 4.0s |
| D | 28 | There is no version of you to optimise.<br>You were already enough before we arrived. | 6.0s |
| End | 32 | NIL · Già abbastanza · Already Enough | 5.0s |

Card text is the unfakeable R4 register: short declaratives, body read from inside, no aspirational future. Card D is the manifesto, placed as the climax before the final walking-away shot.

## Per-shot motion notes (for the image-to-video tool)

Slow cinema means almost-stillness. Default move for every shot: **a 4 to 6 second slow push-in, subject barely moving.** Vary only where the frame invites it:

- Window / curtain frames: let the curtain breathe, light shift. Minimal.
- Hallway / NIL-object frames: very slow push toward the object; faint warm light flicker.
- Hand frames (close-ups): the hand completes one small gesture, then stillness.
- Street / walking frames: a slow lateral drift, or the figure walks one or two steps and the shot holds.
- Still-life / interior frames: locked camera, only ambient light moving.

Avoid: fast moves, zooms that reveal a "before/after", any on-screen number, any transformation beat. The camera observes; it never sells.

## Start-frame / end-frame workflow

If your tool takes a start and an end frame:
- For a **push-in**, use the still as the start frame and a slightly cropped-in version of the same still as the end frame. Clean, controlled motion, no hallucinated content.
- For a **transition between two scenes**, only pair consecutive frames if they share a space; do not morph across unrelated rooms (the AI will invent ugly in-betweens).
- Keep each generated clip 4 to 6 seconds so the editor has trim room.

## Assembly

Animatic built by `film/build_animatic.sh` (ffmpeg). To swap in a real clip later: drop `film/clips/NN.mp4`, and the build script uses the clip in place of the still for shot NN. Re-run to re-cut.
