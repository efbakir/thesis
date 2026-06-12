# 08 — Title candidates: seed work (you decide the final)

## Context for the fresh Claude

You are helping with an MSc Design thesis at Politecnico di Milano. Same framing as prompts 01–07 (critical design and STS).

**Before doing anything**, read these files in order:

1. `/Users/efbakir/thesis/CLAUDE.md`
2. `/Users/efbakir/.claude/projects/-Users-efbakir-thesis/memory/project_supervision_may26.md`
3. `/Users/efbakir/thesis/writings/message_worksheet.md` — **required.** If the worksheet does not exist, stop and refuse to do this task. The title compresses the message; without the user's message work, generating titles is generating noise.
4. `/Users/efbakir/thesis/writings/may22-master.md` Abstract and §1.4 — for the analytical register the title must hold
5. `/Users/efbakir/thesis/reference-theses/` — scan filenames for thesis-title conventions in this program (you do not need to read the PDFs in full; the filenames carry the convention)

## Why this task exists

The May 26 supervisor explicitly asked the user to *find a title for the thesis*. The user has not committed to one. The title compresses the message into 3–10 words. Generating candidates is cheap; choosing among them is the user's call.

## Your output

Save to:

```
/Users/efbakir/thesis/writings/title_candidates.md
```

The output is a **structured list of title candidates with analytical justifications**. The user picks one.

### Structure

1. **Restate the locked message** (one sentence, pulled from `writings/message_worksheet.md` section 1). The titles will be tested against this.

2. **Title candidates** (12–18 candidates organized in 4–6 registers). Each candidate:
   - The title itself (English, ≤10 words)
   - Optional Italian translation (if it lands differently in Italian, note both)
   - Register (see below)
   - What it foregrounds (one line: the mechanism, the subject, the refusal, the contract)
   - What it understates (one line: what the title does not signal that the thesis still does)
   - Fit with message (one line: how directly this title carries the locked message)

### Suggested registers (pick from these and others as fit)

- **The refusal register** (e.g. *Permit Denied*, *Already Enough*, *On Refusing to Be Adequate*, *Against the Dashboard*)
- **The diagnostic register** (e.g. *The Compliance Loop*, *Self as Dashboard*, *Manufactured Insufficiency*)
- **The subject-construction register** (e.g. *The Subject the Apps Construct*, *The Governed User*, *Me, Inc.*)
- **The mechanism register** (e.g. *Metric Compression and Structural Erasure*, *Guilt as Governance*)
- **The theory-anchor register** (e.g. *The Wellness Syndrome at the Interface*, *Digital Taylorism Revisited*)
- **The provocative register** (short, declarative, ≤3 words: e.g. *NIL.*, *Refuse.*, *Below Target*)

For each register, include a subtitle column for candidates that would carry a subtitle. Theses in this program often follow the pattern **Title: Subtitle** (a punchy lead followed by the analytical specification).

3. **Test grid** (Markdown table). Suggested columns:

| Candidate | Carries the message | Holds analytical register | Survives the cover | Survives the viva |
|---|---|---|---|---|

   - "Carries the message" — does the title front-load what the user wrote in worksheet §1?
   - "Holds analytical register" — does the title avoid UX register, hype register, self-help register?
   - "Survives the cover" — does the title work on a black-and-white printed cover without subtitle gymnastics?
   - "Survives the viva" — can the title be defended in front of the program committee without paraphrase?

   Mark each with ✓ / ✗ / partial. Three or four ✓ marks signal a strong candidate.

4. **Top 3 recommendation** (one paragraph each, no longer): the three titles most aligned with the message, with a recommendation note on which the user should sit with first. Do not pick for the user.

5. **Disqualified register list**: titles or registers you considered and rejected, with the rejection reason. This protects the user from re-running the same dead-end candidates.

## Hard constraints

- **No titles that paraphrase popular productivity books.** No "Atomic" anything, no "Deep" anything, no "The Power of" anything.
- **No titles that suggest improvement, balance, or alternative.** The thesis is not proposing better self-improvement.
- **No questions as titles** unless the question is structurally part of the message (e.g. *What Counts as Enough?*). Questions can read as fishing.
- **No subtitles longer than 12 words.**
- **No titles in the wellness register.** No words like "balance," "calm," "mindful," "intention."
- **Do not invent or paraphrase content from the worksheet.** Pull the message sentence verbatim.

## How to confirm you're done

- 12–18 candidates organized by register, every one with a one-line fit-with-message justification.
- Test grid populated for all candidates.
- Top 3 recommendation written, with the user holding the final decision.
- Disqualified register list captures the dead ends so the user does not revisit them.
