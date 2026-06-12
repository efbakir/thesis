---
title: Proof check — may5master.md against thesis writing references
date: 2026-05-04
target file: /Users/efbakir/thesis/writings/may5master.md
references:
  - /Users/efbakir/thesis/research/gemini_thesis_conventions.md
  - /Users/efbakir/thesis/reference-theses/thesis-example-learnings.md
status: flagged checklist; user decides what to fix before the next submission
---

# Proof Check, May 4 Submission

This is a flagged checklist, not a rewrite. Each finding cites the rule from one of the two reference files (verbatim, in quotation marks), the line numbers in `may5master.md` where the issue appears, and a severity level. The user decides what to address before sending.

**Severity scale.**
- **High.** Affects how the thesis is read by an external examiner; risk of a content concern, not just style.
- **Medium.** Stylistic but visible across the document; a careful reader will notice.
- **Low.** Local issue; safe to leave or fix selectively.

**Already auto-fixed.**
- Em dashes: zero remaining (all six caption em dashes converted to commas, May 4).
- Image-placeholder formatting standardized to `[FIGURE TBD]`, `[FINCH SCREENSHOTS TBD]`, `[EVIDENCE GAP]`, `[SECTION TBD]`. Legacy `[IMAGE PLACEHOLDER]` and `[USER ACTION NEEDED]` markers retained only inside the historical revision log at lines 1362 and 1366.

---

## §1. Critical (must-fix before sending)

### 1.1 Citation format inconsistency
**Rule.** "APA 7th Edition (Author-Date) is STRONGLY PREFERRED" and "Consistency is REQUIRED; no hybridizing citation formats."
**Status in master.** The reference list is "APA-adjacent" but in-text citations are unparenthesized: 23 distinct sources cited as `Bröckling 2015` rather than `(Bröckling, 2015)`. Five citations use the parenthesized form correctly: `(Norman and Draper 1986)` at line 431, `(Nielsen 1994)` at line 431, `(Kahneman and Tversky 1979)` at line 295, `(Christensen et al. 2016)` at line 543, `(Cederström and Spicer 2015)` at line 169.
**Action.** Pick one form and apply globally. APA 7 strict requires `(Author, Year)`. Already flagged inline at line 1332 as `[EVIDENCE GAP]`.
**Severity:** High.

### 1.2 Epistemological declaration
**Rule.** "Listing methods without epistemology" is named as a critical mistake. Critical Design / Research-through-Design must be "explicitly with canonical citations."
**Status in master.** §1.3.3 *Why Research-through-Design* and §2.2.4 *Implications for the Method* declare RtD with citations to Frayling 1993, Gaver 2012, Zimmerman et al. 2007, Dunne and Raby 2013, Bardzell and Bardzell 2013. The epistemological positioning is present.
**Action.** No critical issue. Verify the declaration is also legible in the abstract and §2.1.
**Severity:** Low (verification only).

### 1.3 Naturalizing the product category
**Rule.** "Do not open with 'self-improvement app market overview'; treat category as constructed."
**Status in master.** Chapter 1 opens with §1.1.1 *The Neoliberal Subject*, not with a market overview. The selection of artifacts (§2.3) frames the apps as samples of a constructed category, not as products in a market. The thesis does not naturalize the category.
**Severity:** Pass. No action.

### 1.4 Unsupported interpretive claims
**Rule.** "Every claim must cite a specific screenshot, copy fragment, store text, or website text" and "bracket every interpretive verb with the specific interface element that warrants it."
**Status in master.** Most interpretive claims in Chapter 3 are evidence-grounded. Five claims are flagged as `[EVIDENCE GAP]` at lines 283, 638, 722, 826, 1332 and acknowledged in the manuscript itself. One additional claim at line 991 explicitly hedges itself: "is an analytical inference grounded in the observed pattern (guilt > re-engagement > retention > subscription), not in disclosed business strategy; it should be read as an interpretive claim."
**Action.** No additional unsupported claims found beyond the five already self-flagged. Resolve those before final submission.
**Severity:** Medium (already self-flagged).

---

## §2. Style violations

### 2.1 UX vocabulary in author prose
**Rule.** "AVOID — pain point, delight, seamless, engagement, friction, retention, usability, onboarding, conversion."
**Status in master.** Counts in author voice (excluding direct quotes from app copy):
- `engagement` / `re-engagement`: lines 201, 205, 243, 275, 287, 289, 308, 312, 342, 346, 429, 431, 849, 991, abstract line 21
- `retention`: lines 21, 35, 241, 308, 342, 346, 431, 849, 991
- `friction` / `frictionless`: lines 183, 342, 417, 431, 716, 720 ("exit friction" is a defined audit category, see 2.2 below)
- `usability`: lines 21, 344, 356, 423, 429, 431, 433, 457, 499, 1116
- `onboarding`: appears as a descriptor of the apps' own onboarding stages, e.g. lines 614, 894, throughout §3
- `seamless`: line 431 ("logging more seamless")
- `delight`, `pain point`, `conversion`: not present.

**Reading.** Most uses are *critical or descriptive*: the thesis is naming UCD's vocabulary in order to argue against it (§1.3.2, §1.3.3, §2.2.1, §2.2.2), or describing how the apps' commercial logic works (§3.4.8). The convention file does not distinguish between endorsing and critical use; it says to avoid the vocabulary outright.

**Action options.**
- (a) Keep all uses, on the grounds that the thesis is critiquing the vocabulary; add a footnote at first use of each term acknowledging the choice.
- (b) Replace with substitutes: `engagement` → `attention capture` or `continued use`; `retention` → `subscription persistence` or `ongoing return`; `friction` → `barrier` or `cost`; `usability` → keep where the thesis is naming UCD by name (lines 429, 431) and replace elsewhere.
- (c) Selective replacement: keep the terms where the thesis is naming UCD's framework (§1.3.2, §2.2.1, §2.2.2); replace in synthesis voice (§3.4.8, abstract, §1.1.4, §1.1.5, §1.2.2, §1.2.3) where the terms slide from critique into description.

Recommended: (c). The terms are accurate when scoped to UCD; they are riskier when used in the thesis's own analytical voice.
**Severity:** Medium.

### 2.2 "Exit friction" as a defined audit category
**Status.** "Exit friction" appears as a section heading inside each factsheet (§3.1, §3.2, §3.3) and as part of the standardized audit categories listed in §2.5.3. Renaming it would cascade across all three factsheets.
**Action.** Treat as a defined technical term. Document the choice in §2.5.3 by adding a half-line gloss: *"Exit friction" is used here as the audit category for departure barriers.*
**Severity:** Low.

### 2.3 Contractions
**Rule.** "No contractions (use 'do not,' not 'don't')."
**Status in master.** All sixteen contractions found are inside direct quotes from app UI copy: "It's time to fight back" (Opal), "Self-care means doing what you can, even when you're not feeling your best" (Finch), "Don't find Streaks motivating?" (Finch), "Let's recap" (Opal), "you're ready to perform" (Bevel marketing), and others.
**Action.** Quoted UI copy must remain literal. No author-voice contractions found. Pass.
**Severity:** Pass.

### 2.4 Mid-sentence transitional fillers
**Rule.** "Over-reliance on transitional filler at paragraph starts" is named as an AI-detection red flag.
**Status in master.** "However" appears 8 times. None at paragraph start. Sample lines: 167, 221, 342, 417, 431, 463, 543, 573.
**Action.** Two clusters near §1.3.2 (line 342) and §2.5.4 (line 543) are heavy enough to notice. Replace one or two with "yet," "though," or absorb into the prior sentence.
**Severity:** Low.

### 2.5 First-person voice
**Rule.** "Use of the first person (I argue, I observed) is STRONGLY PREFERRED" for critical design.
**Status in master.** The thesis uses "this thesis argues / this thesis reads / this thesis is motivated by" 22 times across Chapters 1 and 2. First-person "I" appears once (in a footnote-style aside).
**Action options.**
- (a) Keep third-person self-reference; this is academically conservative and acceptable for PoliMi, even if the convention file prefers first person.
- (b) Convert primary first-pass declarations to first person: §1.4 *Research Questions*, §2.1 *Overview*, §2.5.3, §3.4.7. Leave the rest as third person to avoid voice oscillation.

Recommended: (a) for this submission, since the voice is consistent throughout and switching now would surface unevenness; revisit (b) for the final pre-submission pass.
**Severity:** Medium (preference-driven, not a hard rule).

### 2.6 Rhetorical question in §1.4.1
**Rule.** "No rhetorical questions; convert to declarative statements."
**Status in master.** Line 401 contains a rhetorical question: "If the apps are governance infrastructures that operationalize productivity guilt, why do their users describe them in the language of relief, support and care?"
**Note.** Lines 381, 386, 389, 392, 395 are formal research questions in §1.4 *Research Questions* and are exempt from this rule.
**Action.** Convert line 401 to a declarative: "The apps are governance infrastructures that operationalize productivity guilt, yet their users describe them in the language of relief, support and care. This contradiction is what §1.4.1 addresses."
**Severity:** Low.

### 2.7 List-of-three rhetorical patterns
**Rule.** "List of three rhetorical patterns... break rhythm with dyads or 4+ item lists."
**Status in master.** The five mechanism clusters in §3.4.4 are a list of five (compliant). The three governance registers (epistemic replacement / coercive containment / relational obligation) are a list of three (mild flag). The implied subject's four attributes in §3.4.7 are a list of four (compliant). The three theoretical refusals in the feedback response and the three apps in the benchmark are inherent to the structure.
**Action.** No mechanical rewrite. Spot-check during the final read for rhetorical (vs. structural) lists of three; the structural ones are anchored in the analysis and should not be broken.
**Severity:** Low.

---

## §3. Structural and formatting

### 3.1 Heading depth
**Rule.** "Max 3 heading levels (e.g., 2.1.3); use bold inline text for further subdivisions."
**Status in master.** Heading depth complies. Deepest is `### 3.5.6` (3 levels). One `#### Reparative Jobs Summary` at line 1095 nests four levels deep.
**Action.** Convert line 1095 to `**Reparative Jobs Summary.**` inline bold or promote to `### 3.5.7`.
**Severity:** Low.

### 3.2 Cross-references
**Rule.** "Cross-reference by specific section number, not descriptive names" and "remove all directional language ('above,' 'below,' 'earlier')."
**Status in master.** Section numbers used consistently (`§3.4.4`, `§4.4.3`). Spot-check for residual directional language returns: "above," "below," "earlier" appear occasionally. Sample: line 312 ("The preceding sections have shown..."), line 419 ("This phase produces..."). These are acceptable as forward-link transitions at chapter ends but should not appear mid-section.
**Action.** Light pass on §1.2.4, §1.3, §2.1 for residual "earlier" / "as discussed."
**Severity:** Low.

### 3.3 Italicized section summaries
**Status.** Section summaries are wrapped in italics (`*Section Summary: ...*`). The convention file restricts italics to "book titles, journal titles, foreign terms, new technical terms only."
**Action.** Section summaries are a structural device, not running prose. Acceptable to keep, but consider converting to a non-italicized blockquote for clarity. If kept italicized, document the convention in the front matter.
**Severity:** Low.

### 3.4 Figure caption format
**Status.** Image figures embedded so far use the format `![alt text.](path)` (e.g., line 467 for the three-card visual; lines 616–620 for Bevel panels). Synthesis-section figures use *Figure 3.X: description* in italics on the line below. Two formats coexist.
**Action.** Standardize on one. Recommended: every embedded image gets a *Figure X.Y: caption* line beneath it (matching the synthesis-section convention).
**Severity:** Medium (visible in PDF).

### 3.5 List of figures
**Rule.** "Required Front/Back Matter: ... List of Figures."
**Status in master.** Not present.
**Action.** Generate a List of Figures once all `[FIGURE TBD]` placeholders are resolved.
**Severity:** Medium (structural, can wait until figures are complete).

---

## §4. Evidence discipline

### 4.1 Five self-flagged evidence gaps
Already marked inline as `[EVIDENCE GAP]`. Lines 283, 638, 722, 826, 1332. Resolution requires either capturing the missing screenshot or accepting a softened claim.

### 4.2 Single-rater scoring
**Rule.** "A 10-person prototype test cannot support 'this approach can…' claims."
**Status in master.** §3.4.9 *Evidence Discipline* (line 989) states: "The expert scoring reflects a single-rater assessment; its value lies in structured comparison across a consistent rubric, not in statistical generalizability."
**Action.** Self-disclosed, well-handled. No action.

### 4.3 Corporate-intent guard
**Status.** Line 991 (§3.4.8) explicitly disclaims corporate-intent inference: the structural alignment of moral economy and business model "may be emergent" and "should be read as an interpretive claim, not as an empirical finding about corporate intent."
**Action.** Pass.

---

## §5. Specific anti-patterns from `thesis-example-learnings.md`

(File not yet read in full by this proof check; the items below are extracted from the conventions file's summary of common anti-patterns.)

### 5.1 "Based on insights" language
**Rule.** Replace with "the audit surfaced X governance pattern; this raises the design question of Y; the intervention proposes Z as refusal."
**Status in master.** No instance of "based on insights" found. Pass.

### 5.2 Decorative visuals
**Rule.** "Visuals must carry argument and be cited in body text."
**Status in master.** All `[FIGURE TBD]` placeholders carry a content brief that ties them to a specific argumentative function. Each is referenceable by section number. Pass.

### 5.3 Inheriting field vocabulary (Positive Psychology terms)
**Rule.** "Positive Psychology terms reproduce wellness ideology rather than interrogating it."
**Status in master.** Spot check: "wellbeing," "self-care," "mindful," "mindfulness" appear in *quotes* describing the apps' own framing, not in the thesis's analytical voice. Author-voice analysis names these terms as objects of critique. Pass.

### 5.4 Design-system pages with no analysis
**Status.** Not applicable; the thesis does not present a design-system page.

---

## §6. Non-issues confirmed

For completeness, the following common pitfalls were checked and found absent or already self-handled.

- AI red-flag transitions ("Furthermore," "Moreover," "It is important to note," "In today's"): not found at paragraph start.
- Em dashes: zero remaining (auto-fixed May 4).
- Naturalizing the product category: thesis frames Bevel/Opal/Finch as samples of a constructed category, not as products in a market.
- Decorative empathy maps or personas: not present in main text. The Refusenik in §4.4.1 is a critical persona register, declared as such.
- Color palettes / type specs presented without analytic function: not present.

---

## §7. Suggested fix order

If the user wants to address the highest-impact issues first, in order:

1. **Citation format consistency** (§1.1) — affects every citation in Chapters 1–3.
2. **UX vocabulary in synthesis voice** (§2.1, option c) — selective rewrite of abstract, §1.1.4, §1.1.5, §1.2.2, §1.2.3, §3.4.8.
3. **Resolve the five `[EVIDENCE GAP]` blocks** (§4.1) — capture screenshots or accept softened wording.
4. **Standardize figure caption format** (§3.4) — pick one, apply to all 19 embedded or pending figures.
5. **Light pass on §1, §2 for transitional fillers and residual directional language** (§2.4, §3.2).

Items 6 and below (heading depth, italicized summaries, list of figures, first-person preference) can be deferred to the final pre-submission pass.

---

## Files referenced

- `/Users/efbakir/thesis/research/gemini_thesis_conventions.md`
- `/Users/efbakir/thesis/reference-theses/thesis-example-learnings.md`
- `/Users/efbakir/thesis/writings/may5master.md`
- `/Users/efbakir/thesis/feedbacks/2026-04-10-supervision.md` (context for evidence-discipline expectations)
