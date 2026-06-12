# Chapter 3.4 Patch: Restructure for Tight Flow

This document is a paste-and-replace patch for Section 3.4 of apr10.pdf. Apply it in the source authoring tool. The patch resolves the section-label/content misalignment from 3.4.5 onward, fills the two empty headers (3.4.8, 3.4.9), and reorders subsections so the analytical arc flows without backtracking.

---

## What changes vs. apr10.pdf

| apr10 section | Becomes | Change |
|---|---|---|
| 3.4.1 Comparative Scoring Overview | 3.4.1 Comparative Scoring Overview | No change |
| 3.4.2 Governance Positioning (mixed: 7-step loop + map) | 3.4.2 Three Domains, One Governance Logic + 3.4.3 Governance Positioning Map | Split into two sections |
| 3.4.3 Recurring Governance Mechanisms | 3.4.4 Recurring Governance Mechanisms | Renumber only |
| 3.4.4 Metric-intensity Comparison (mixed: register prose + tables) | 3.4.5 Metric-intensity Comparison + 3.4.6 Divergent Governance Registers | Split into two sections |
| 3.4.5 "Three Domains, One Governance Logic" (mislabeled, content = subject model) | 3.4.7 Shared Subject Model | Relabel + renumber |
| 3.4.6 "Divergent Governance Registers" (mislabeled, content = guilt as resource) | 3.4.8 Guilt as a Shared Governance Resource | Relabel + renumber |
| 3.4.7 "Shared Subject Model" (mislabeled, content = evidence discipline) | 3.4.9 Evidence Discipline | Relabel + renumber |
| 3.4.8 Guilt as a Shared Governance Resource (EMPTY) | (folded into new 3.4.8 above) | Remove duplicate |
| 3.4.9 Transition to Design Translation (EMPTY) | 3.4.10 Transition to Design Translation | New content (below) |

Net: 9 sections → 10 sections. Two empty headers eliminated. All content relabeled to match what it actually says. Reading order tracks the analytical arc.

---

## Final structure

3.4.1 Comparative Scoring Overview 3.4.2 Three Domains, One Governance Logic 3.4.3 Governance Positioning Map 3.4.4 Recurring Governance Mechanisms 3.4.5 Metric-intensity Comparison 3.4.6 Divergent Governance Registers 3.4.7 Shared Subject Model 3.4.8 Guilt as a Shared Governance Resource 3.4.9 Evidence Discipline 3.4.10 Transition to Design Translation

---

## Concrete operations

### 3.4.1 Comparative Scoring Overview **No change.** Keep the radar chart, the scoring matrix paragraph, and the caption as they appear on pages 45-46.

### 3.4.2 Three Domains, One Governance Logic (RELABEL + EXTRACT)

Replace the current 3.4.2 header "Governance Positioning" with **"Three Domains, One Governance Logic."** Keep the existing prose that opens "The factsheets confirm that each app governs a different dimension of everyday life through distinct mechanisms..." and the 7-step compliance sequence (1-7). Keep the closing paragraph beginning "This sequence is not a coincidence of product design..." End the section there.

**Move the 2x2 map and its surrounding prose to a new 3.4.3 section.**

### 3.4.3 Governance Positioning Map (NEW SECTION FROM EXTRACTED CONTENT)

Insert a new header: **"3.4.3 Governance Positioning Map."**

Body text (use the existing caption + reading paragraph, with a short new opening sentence to bridge from 3.4.2):

> If the seven-step compliance sequence describes the structural logic that
> all three cases share, the next question is how each application positions
> itself within the available governance space. Figure 3.2 maps the three
> cases along two axes: restriction intensity (soft nudge to hard lockout)
> and locus of evaluative authority (system-directed to self-directed).
>
> [Insert Figure 3.2 Governance Positioning Map here, as currently on page 47.]
>
> The three apps occupy distinct quadrants. Bevel and Opal share a
> system-directed orientation but diverge on restriction: Bevel governs
> through what the score says, Opal through what the interface prevents.
> Finch sits just below the midline: nominally self-directed and
> restriction-free, but its relational obligation and dense reward economy
> (5/5 extrinsic conditioning) produce governance pressure that is soft in
> form and persistent in effect. The empty lower-right quadrant (hard
> lockout, self-directed) is structurally incoherent, confirming that the
> three cases cover the viable governance space.

### 3.4.4 Recurring Governance Mechanisms (RENUMBER ONLY)

Change header from "3.4.3" to **"3.4.4."** Keep all body content (the five mechanism descriptions, the clustering diagram, and the closing paragraph about the five mechanisms operating as a sequential infrastructure).

### 3.4.5 Metric-intensity Comparison (RENUMBER + TRIM)

Change header from "3.4.4" to **"3.4.5."**

**Remove the opening section** that begins "While the governance logic is shared, the three apps operationalize it through markedly different registers..." and contains the three "Bevel: epistemic governance," "Opal: coercive governance," "Finch: relational governance" paragraphs. This content moves to the new 3.4.6.

**Replace the section opening with a brief bridging paragraph:**

> The five mechanisms identified in 3.4.4 vary in intensity across the
> three cases. The metric compression mechanism alone, foregrounded as the
> precondition for moral evaluation, deserves close case-by-case
> comparison. Tables 3.1, 3.2, and 3.3 below detail how each application
> compresses experience, makes the compression visible, couples it to
> moral judgment, links it to repair, and grounds its metric authority.

Keep the three detailed tables (Bevel, Opal, Finch) as they appear on pages 51-52.

### 3.4.6 Divergent Governance Registers (NEW SECTION FROM EXTRACTED CONTENT)

Insert a new header: **"3.4.6 Divergent Governance Registers."**

Body content is the prose currently buried at the start of 3.4.4 (page 51), with a short bridging opening:

> While the metric tables in 3.4.5 detail how each application compresses
> experience into a single evaluative signal, the broader governance
> register through which each operates is distinct. These differences
> matter because they determine how the subject experiences governance and
> how resistance might be organized.
>
> **Bevel: epistemic governance.** Bevel governs primarily through
> knowledge claims. The system's authority rests on the assertion that
> computed interpretation is more reliable than embodied sensation. The
> subject is told when to push and when to pause, not because the
> interface restricts action, but because the score carries epistemic
> weight that the body's own signals cannot match. Guilt is activated
> through the gap between biological state and computed target, and
> repair is framed as consulting the system's interpretation. This is
> the quietest form of governance in the benchmark: no lockouts, no
> social pressure, no gamification economy. The subject is managed
> through the belief that the dashboard knows them better than they
> know themselves. The theoretical anchor is datafication as epistemic
> replacement: numbers override felt experience.
>
> **Opal: coercive governance.** Opal governs through restriction,
> escalation, and comparative moral accounting. The system's authority
> rests on the assumption that the user will fail without containment.
> The subject is physically prevented from accessing blocked apps,
> penalized for snoozing, and architecturally blocked from circumventing
> the system through Screen Time settings or app deletion. Guilt is
> activated through comparative deltas, lifetime projections, and peer
> leaderboards. Repair is framed as accepting stronger restriction or
> restarting a session. This is the most paternalistic form of
> governance in the benchmark: the interface treats the user as an
> adversary of their own stated intentions. The theoretical anchor is
> Digital Taylorism as coercive management: the subject is policed
> because they cannot be trusted.
>
> **Finch: relational governance.** Finch governs through care
> obligation, emotional dependency, and a dense reward economy. The
> system's authority rests not on computed truth or physical restriction
> but on the affective bond between the user and a virtual dependent.
> The subject is not told they are "below target" or locked out of
> their phone; they are reminded that their bird needs care, that goals
> remain incomplete, and that consistency is how one demonstrates
> self-compassion. Guilt is activated through relational neglect (the
> pet), arithmetic incompletion (goals left), and continuity loss
> (broken streak). Repair is framed as small acts of renewed care.
> This is the warmest form of governance in the benchmark, but
> structurally it is no less effective at converting deviation into
> re-engagement. The theoretical anchor is the Wellness Syndrome as
> moral obligation: self-care is reframed from intrinsic need into a
> duty that must be visibly performed.

### 3.4.7 Shared Subject Model (RELABEL + RENUMBER)

Change the header currently labeled "3.4.5 Three Domains, One Governance Logic" to **"3.4.7 Shared Subject Model."** No body content change. The existing prose (four-characteristic subject model: informationally insufficient, motivationally deficient, morally accountable for variance, restorable through compliance) and closing paragraph remain unchanged.

### 3.4.8 Guilt as a Shared Governance Resource (RELABEL + RENUMBER)

Change the header currently labeled "3.4.6 Divergent Governance Registers" to **"3.4.8 Guilt as a Shared Governance Resource."** No body content change. The existing prose (beginning "The most consequential finding across the three cases is that guilt is not a byproduct of these systems...") remains unchanged.

**Delete the standalone empty 3.4.8 header** that currently appears on page 54. The content has been moved to its proper position above.

### 3.4.9 Evidence Discipline (RELABEL + RENUMBER)

Change the header currently labeled "3.4.7 Shared Subject Model" to **"3.4.9 Evidence Discipline."** No body content change. The existing prose (beginning "All interpretive claims in the cross-case synthesis are grounded in interface evidence...") remains unchanged.

### 3.4.10 Transition to Design Translation (NEW CONTENT)

Replace the current empty "3.4.9 Transition to Design Translation" header with the following body:

---

#### 3.4.10 Transition to Design Translation

The benchmark has produced four kinds of analytical output. The first is a comparative scoring profile across six theory-anchored governance dimensions, visualized through a radar chart and a positioning map. The second is a structural account of the compliance loop and the five recurring mechanisms that produce and sustain it. The third is a case-level reading of the three divergent governance registers (epistemic, coercive, relational) through which the same logic is materialized. The fourth is the shared subject model that all three cases construct and the analysis of guilt as a renewable governance resource. Together these outputs constitute a structured diagnosis of how digital self-improvement applications operationalize productivity guilt at the level of interface design.

What the audit cannot do on its own is translate that diagnosis into the form of a critical artifact. The methodology defined in Chapter 2 specifies that the next step is a Research-through-Design intervention that materializes a refusal of one or more of the governance logics identified here. To support that translation, the analysis requires an intermediate step: a reading of each application as a moral repair infrastructure, not as a feature set. The Subverted JTBD framework, introduced methodologically in 2.6 and executed in the section that follows, performs this reading. It names what reparative job each application is repeatedly hired to perform, and therefore what the design intervention must structurally refuse.

The five recurring mechanisms identified in 3.4.4 translate directly into negative design constraints. A critical artifact in this domain must not reduce multidimensional states into single-number verdicts; it must not render deviation from a standard as a legible, countable shortfall; it must not channel difficulty back into the same evaluative framework that produced it; it must not require rest to be earned, tracked, or instrumentally justified; and it must include a mechanism through which structural conditions (illness, disability, caregiving load, crisis) become representable rather than erased. These five refusals do not prescribe what the artifact should do. They define the governance logics it must structurally refuse. The design space is what remains after these refusals.

The three divergent registers identified in 3.4.6 each produce a distinct repair currency: epistemic clarity, enforced restriction, and relational continuity. A single artifact cannot meaningfully refuse all three at once without becoming incoherent. The intervention must select one register as its primary target while acknowledging that the underlying logic is shared. Chapter 4 makes this selection and develops the artifact accordingly.

The chapter that follows therefore does three things in sequence. It positions the design intervention against the audit findings; it specifies the brief through which the artifact is constructed; and it documents the artifact itself, reads it back against the benchmark, and reflects on what the act of making revealed about the governance logic that the prose audit could not surface alone.

---

## Notes for the user

1. The relabeling and renumbering changes are mechanical. They can be done in 15-20 minutes in the source authoring tool.
2. The two extracted sections (3.4.3 Governance Positioning Map and 3.4.6 Divergent Governance Registers) reuse existing prose with small bridging additions. The page count of Ch3 should not change significantly.
3. The new 3.4.10 Transition to Design Translation is the main writing addition (~400 words). It is structured to bridge cleanly into either a Section 3.5 Subverted JTBD (recommended placement, see subverted_jtbd.md) or directly into Chapter 4.
4. All content remains in the critical voice established in Chapters 1-3. No UX language, no engagement framing, no usability claims. Em dashes avoided.
5. After applying this patch, the apr10 master draft can be regenerated from the source authoring tool. The new master should be saved as apr10_v2.pdf or similar to preserve a clean version history.
