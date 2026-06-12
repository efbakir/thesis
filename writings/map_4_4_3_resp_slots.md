# §4.4.3 RESP paragraph slot map

Re-allocation of the 281-word bolted paragraph at `may22-master.md` line 1233 into discrete slots. No new prose. Each slot lists the existing sentences (verbatim openings, character-bounded), the analytical work the slot carries, and the open decision the user must resolve before rewriting.

Source paragraph: `may22-master.md` line 1233 (between `### 4.4.3 The Ecosystem and Its Absorbed Third` at line 1221 and `### 4.4.4 The Ecosystem at Full Depth` at line 1235).

---

## Sentence inventory of the existing paragraph

Numbered for reference. All twelve sentences sit inside one paragraph on line 1233.

| # | Opening | Work it does |
|---|---|---|
| S1 | "During the May 12 to May 22 production sprint…" | Time-bounding the development. |
| S2 | "The form was produced as a three-scenario triptych…" | Names the triptych and the three petitioners. |
| S3 | "The triptych retains the absorption logic." | Anchors back to §4.4.3 paragraphs 2–4 absorption argument. |
| S4 | "It remains inside the Refusenik ecosystem…" | Italian-state grafts list (D.P.R. 445/2000, art. 2 L. 241/1990, *Marca da Bollo €16,00*, *Spazio riservato all'ufficio*). |
| S5 | "The development beyond single-prop status responds to a conceptual demand…" | The "prop shows the apparatus exists, triptych shows what it does" rationale. |
| S6 | "The triptych shows what it does." | Restates S5 in three words. Possible cut: redundant with S5. |
| S7 | "Each filled scenario maps to one of the recurring governance mechanisms identified in §3.4.4." | Bridge sentence to the mechanism map. |
| S8 | "Elena is denied for missing guarantor co-signature under code RESP-103/24…" | Elena scenario → **conditional rest legitimation**. |
| S9 | "Davide is denied for inadmissible co-signature under code RESP-211/24…" | Davide scenario → **structural erasure of context**. |
| S10 | "The anonymous petitioner is denied for non-structural motivation under code RESP-401/24…" | Anonymous scenario → **metric compression** + categorical refusal of unconditioned rest. |
| S11 | "The three denial codes thus operate as a mechanism map made readable inside the artifact world." | Meta-summary of S8–S10. |
| S12 | "The triptych is documented in §4.5 as the carrier of the chapter's mechanism-by-mechanism reading…" | §4.5 and §4.6 forward-references. |

---

## Slot allocation — Option A: keep all three scenarios in §4.4.3

Five paragraph slots inside §4.4.3, replacing the single line 1233 block. Word budgets are caps, not floors.

| Slot | Carries | Sentences | Word cap | What it does |
|---|---|---|---|---|
| **A0** Triptych framing | Production sprint + triptych announcement + absorption retention + Italian-state grafts + "shows what it does" rationale | S1, S2, S3, S4, S5 *(or S6, not both)*, S7 | ≤ 110 | Closes the absorption argument with the development-beyond-single-prop move. Bridge to the three scenarios. |
| **A1** Elena scenario | RESP-103/24 → conditional rest legitimation | S8, + one user-written topic sentence | ≤ 80 | First mechanism literalisation. Rest must be vouched for by an authorised third party; applicants without a guarantor are made ineligible by structure. |
| **A2** Davide scenario | RESP-211/24 → structural erasure of context | S9, + one user-written topic sentence | ≤ 80 | Second mechanism literalisation. The form refuses care directed at a third party as the applicant's own structural reason. |
| **A3** Anonymous scenario | RESP-401/24 → metric compression + categorical refusal of unconditioned rest | S10, + one user-written topic sentence | ≤ 90 | Third mechanism literalisation. The form has no input slot for "I am tired and require no further documented reason." |
| **A4** Mechanism-map close + forward-refs | Meta-summary + §4.5 + §4.6 pointers | S11, S12 | ≤ 50 | Closes the subsection and hands off to §4.5 / §4.6. |

Word check: ≤ 410 across A0–A4 vs. 281 in current single-paragraph block. Allowed budget for three user-written topic sentences: ≤ 50 words (≈17 each).

User-written elements per slot (these are the only prose additions; no claim is added that the existing sentences do not already make):
- A1, A2, A3 each need one topic sentence that names the scenario and the mechanism before the existing RESP sentence runs. The diagnostic forbids generated prose; the user writes 12–17 words per slot.
- A4 may also need a one-clause stitch between S11 and S12 if the reader-trip is harsh.

---

## Slot allocation — Option B: move scenarios to §4.5, keep only framing here

Two paragraph slots in §4.4.3, three relocated to §4.5.

| Slot | Carries | Sentences | New location |
|---|---|---|---|
| **B0** Triptych framing | S1, S2, S3, S4, S5 *(or S6)*, S7 *(adjusted: cut the §3.4.4 mechanism bridge if scenarios move)* | Stays at §4.4.3 line 1233 |
| **B1** Absorption restatement | S11 modified to drop the "operate as a mechanism map" claim, since the map now lives in §4.5 | Stays at §4.4.3 line 1233 |
| **B2** §4.5 Elena cell | S8 + scenario topic sentence | Moves to §4.5 Bevel / conditional rest legitimation row, or to a new §4.5.2 sub-paragraph |
| **B3** §4.5 Davide cell | S9 + scenario topic sentence | Moves to §4.5 structural erasure row |
| **B4** §4.5 Anonymous cell | S10 + scenario topic sentence | Moves to §4.5 metric compression row |
| **B5** §4.5 cross-reference | S12 *(adjusted to point back to §4.4.3 only for the absorption argument, not for the mechanism mapping)* | Closes §4.5 mechanism table |

Cost of Option B: §4.5 outline (`outline_4_5.md` §2 matrix) currently assigns scenarios to mechanism rows; this option formalises that move. §4.4.3 becomes shorter and cleaner; §4.5 carries the mechanism-by-mechanism load that the outline already commits it to.

Cost of Option A: §4.4.3 carries five short paragraphs where it currently carries one long one. The mechanism map is doubled (here and in §4.5).

---

## Decision the user must make before rewriting

Pick A or B. The diagnostic (§B.4.4.3 Q1 and Q2 in `second_half_diagnostic.md`) does not pre-decide. Two anchors that may help the decision:

- The §4.5 outline (`outline_4_5.md`) already commits §4.5 to a comparison matrix with mechanism rows. If §4.5 is written against that matrix, the scenarios *will* re-appear there. Option A keeps them in two places; Option B keeps them in one.
- §4.4.3 paragraphs 1–4 (lines 1225, 1227, 1229, 1231) carry the absorption rationale. They do not depend on the scenarios. If the scenarios move out, paragraphs 1–4 stay intact.

Recommendation register (not a decision): if §4.5 is being written against the outline, Option B reduces redundancy and keeps §4.4.3 doing the one job §4.4.3 is for. Option A is correct only if §4.5 ends up taking a different shape than the outline currently specifies.

---

## Open inconsistencies surfaced while mapping

1. **S10 mechanism claim is doubled.** S10 says RESP-401/24 literalises "*metric compression and the categorical refusal of unconditioned rest*." Two mechanisms in one scenario; the other two scenarios cite one mechanism each. Either the anonymous scenario is doing double duty or the wording is loose. The §4.5 matrix in `outline_4_5.md` §2 should resolve this — when the user moves to that matrix (Option B) or restates the mapping (Option A), the claim has to be singular or has to acknowledge the doubling explicitly.
2. **S5 and S6 are near-duplicates.** S5: "The development beyond single-prop status responds to a conceptual demand the prop framing could not meet: a single unfilled form shows that the artifact world contains a deficit-accounting apparatus, but cannot show what that apparatus *does*." S6: "The triptych shows what it does." Keep one. S5 carries the rationale; S6 is a beat.
