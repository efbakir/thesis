---
title: '"Application for Daily Rest Permit" — production spec (rev 2)'
purpose: >-
  Hand-off spec for the bureaucratic artifact in the Refusenik ecosystem
  (per §4.4.1, §4.4.3 of may5_deliverable.md). The artifact is a triptych of
  three A4 forms: each filled by a different fictional applicant under different
  conditions, each stamped Respinta (rejected) under a different denial code.
  Together the three forms show the system as designed to deny across every
  category of rest-petition.
target deliverable: three A4 PDFs (one per applicant), produced from a single master template
turnaround: 6 hours focused work for the master plus three filled variants
revision: from rev 1 dated May 12. Two changes. Language shifted to English petitioner-facing on Italian institutional framing. Artifact shifted from blank/non-participation to triptych of filled-and-denied.
register: functional
register_rationale: >
  The form imitates the working state-document genre (Permesso di Soggiorno,
  INPS, Agenzia delle Entrate). Its critical force depends on being read as
  authentic petition-and-denial paperwork before suspicion arrives. The triptych
  staging adds an argumentative layer (each variant denies on a different
  ground), but the medium itself reads as a thing that gets filled, stamped, and
  processed.
---

# Form artifact: Application for Daily Rest Permit / Istanza di Permesso Quotidiano di Riposo

## 1. Critical anchor

This form refuses *conditional rest legitimation* and *structural erasure of context* simultaneously. The refusal does not happen by parodying bureaucracy. It happens by **literalizing what the apps already do invisibly**. Bevel, Opal, and Finch all issue conditional permission to rest, and all of them require the petitioner to render their structural conditions legible to the system before being granted compliance status. This form makes those operations explicit, in the most boring possible visual register, so that the violence is in the genre, not in the joke.

Three rules of execution:

1. **No parody.** No winks, no exclamation marks, no Comic Sans, no obvious-tell typography. The viewer must read the form as authentic for the first ten seconds before suspicion arrives.
2. **English petitioner-facing text on Italian institutional framing.** The form addresses the applicant in English. The state speaks Italian. The seal, legal citations, footer regulation references, marca da bollo, and "Spazio riservato all'ufficio" stamp box stay Italian. The fields, declarations, and applicant-side instructions are English. This mirrors the real condition of Italian state forms when they extend their reach to non-Italian residents (Permesso di Soggiorno kit, Agenzia delle Entrate guidance for foreign taxpayers). The split is itself critical: the state imagines its rest-petitioners as the same English-speaking international resident that Bevel and Opal target. Italian carries the institutional voice; English carries the address to the petitioner.
3. **Three filled and denied versions, presented as a triptych.** Each applicant exhausts a different refusal position. Each denial code points to a different mechanism failure. The argument is that the form is structurally designed to deny across every category of rest-request. This is a deliberate shift from rev 1's "blank form, refusal as non-participation" framing: a standalone meeting artifact cannot rely on the apartment installation context, where a blank form among utility bills carries refusal. Three filled and denied versions make the system's denial visible without that supporting installation. Both readings are theoretically defensible. The triptych works alone.

For the actual applicant data, conditions, justifications, and denial codes, see `artifact_permit_form_scenarios.md`.

## 2. Genre references

Lift the visual grammar from these, do not invent it:

- Permesso di Soggiorno application kit (Mod. 209 / Kit Postale)
- INPS forms (e.g., SR163, Modulo Detrazioni)
- Agenzia delle Entrate Modello Redditi PF
- Comune di Milano "Richiesta" municipal request forms
- Politecnico di Milano "Istanza al Rettore" template

Recurring features to imitate exactly:

- Two-column lower section labeled *"Spazio riservato all'ufficio / Office use only"* (now bilingual header)
- *Marca da Bollo €16,00* stamp box top-right
- Form code top-left: `Mod. PQR-26/A` (PQR = Permesso Quotidiano di Riposo)
- Italian legal references in footer: *"La presente istanza è regolata dal Regolamento (UE) 2024/00X..."* with fabricated regulation number
- Tiny GDPR/Privacy notice at the bottom, body 6pt
- Watermark or microprinting (optional)
- Many dashed underline fields, sparse rectangular checkbox columns
- Real Italian administrative deadlines cited verbatim (art. 2 L. 241/1990 = 60-day processing window)

## 3. Typography


| Element                                                             | Type                                                 | Size                                 |
| ------------------------------------------------------------------- | ---------------------------------------------------- | ------------------------------------ |
| Header (authority name, Italian primary)                            | Titillium Web Bold                                   | 11pt                                 |
| Header (English subtitle)                                           | Titillium Web Regular Italic                         | 8pt                                  |
| Form code (top-left)                                                | Titillium Web Regular                                | 8pt, all caps, tracked +50           |
| Title block (English primary)                                       | Titillium Web Bold, all caps                         | 14pt                                 |
| Title block (Italian subtitle)                                      | Titillium Web Regular Italic                         | 10pt                                 |
| Section labels (English primary, Italian secondary)                 | Titillium Web Semibold                               | 9pt all caps; Italian at 8pt regular |
| Body / field labels                                                 | Titillium Web Regular                                | 8pt                                  |
| Italian institutional anchors (Spazio riservato, footer legal text) | Titillium Web Regular                                | 8pt                                  |
| Privacy notice                                                      | Titillium Web Regular                                | 6pt                                  |
| Dashed field rules                                                  | 0.5pt, dashes 2-2                                    |                                      |
| Filled applicant text in scenarios                                  | Titillium Web Regular at 8pt, or handwritten effect  | 8pt                                  |
| Denial stamp                                                        | "RESPINTA / REJECTED", overprinted on office-use box | 14pt all caps, oxblood red           |


Titillium Web is the Italian government default. Free on Google Fonts. Do not substitute. If unavailable, Arial works as final fallback; never use Helvetica Neue (reads design-school).

Color: black on warm off-white (#FAF6EE). Single muted institutional ink for the seal: *blu istituzionale* #1F2C5C. Denial stamps in oxblood red #8B0000.

## 4. Issuing authority

Fictional but plausible. Recommendation (unchanged from rev 1):

**AUTORITÀ NAZIONALE PER LA REGOLAZIONE DEL BENESSERE QUOTIDIANO**
*National Authority for the Regulation of Daily Wellbeing*
Sede legale: Via dell'Adeguatezza, 1 — 00187 Roma

Notes:

- "Autorità" is the correct register for Italian independent regulatory agencies (Garante della Privacy, AGCOM, ANAC). Signals administrative-judicial weight.
- "Adeguatezza" (adequacy) is the only place where the satire surfaces, and only as a quiet pun.
- Seal: a simple geometric mark. Stylized scales of justice replaced with a horizontal bar (a target line, indistinguishable from a wellness app's "target band"). Seal carries only "ANRBQ — REPUBBLICA ITALIANA" in Italian. 35mm circle, top-left.
- The English subtitle (National Authority for the Regulation of Daily Wellbeing) appears in italic below the Italian header, not on the seal itself.

## 5. Page structure (A4, 210 × 297 mm, portrait)

```
┌────────────────────────────────────────────────────────────────────┐
│  [SEAL]   AUTORITÀ NAZIONALE PER LA REGOLAZIONE                    │
│           DEL BENESSERE QUOTIDIANO                  [Marca Bollo]  │
│           National Authority for the Regulation                    │
│           of Daily Wellbeing                                       │
│           ─────────────────────────────────                        │
│           Sede legale: Via dell'Adeguatezza, 1 — 00187 Roma        │
│                                                                    │
│  Mod. PQR-26/A · Vers. 03                                          │
│                                                                    │
│  APPLICATION FOR DAILY REST PERMIT                                 │
│  Istanza di Permesso Quotidiano di Riposo                          │
│  ─────────────────────────────────────────────────────────────     │
│                                                                    │
│  § 1. APPLICANT DETAILS / Dati del Richiedente                     │
│  Surname / Cognome ___________________                             │
│  First name / Nome ___________________                             │
│  Italian Tax Code (Codice Fiscale) ___________________________     │
│  Date of birth __ / __ / ____    Place of birth _______________    │
│  Residence (Street, No., Postcode, Municipality, Province)         │
│  __________________________________________________________        │
│                                                                    │
│  § 2. PRELIMINARY DECLARATION / Dichiarazione Preliminare          │
│  The undersigned, pursuant to Articles 46 and 47 of D.P.R.         │
│  445/2000, aware of the criminal liability provided for false      │
│  declarations under Italian law, DECLARES the following:           │
│                                                                    │
│  § 3. STRUCTURAL CONDITIONS / Condizioni Strutturali (mandatory)   │
│  The applicant is required to declare the conditions justifying    │
│  the request. Tick all applicable items and attach supporting      │
│  documentation:                                                    │
│                                                                    │
│  ☐ Ongoing illness (attach medical certificate, max 30 days)       │
│  ☐ Post-operative convalescence                                    │
│  ☐ Caregiving load for a third party (family member / minor /     │
│      non-self-sufficient person), specify _____________________    │
│  ☐ Housing or income precarity (ISEE below threshold)             │
│  ☐ Documented psychological distress (attach DSM-5 diagnosis)     │
│  ☐ Recent bereavement (within 90 days), degree of kinship ____    │
│  ☐ Other structural reason: _________________________________     │
│                                                                    │
│  § 4. JUSTIFICATION FOR REST / Giustificazione del Riposo          │
│  Maximum 400 characters. State the reasons why the applicant is    │
│  unable to fulfill the ordinary obligations of productivity on     │
│  the indicated day:                                                │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │                                                             │   │
│  │                                                             │   │
│  │                                                             │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                    │
│  § 5. DATE REQUESTED / Data Richiesta                              │
│  Date of requested rest: __ / __ / ____                            │
│  Duration: ☐ Full day   ☐ Half day                                 │
│                                                                    │
│  § 6. CO-SIGNATURE / Co-firma                                      │
│  This application requires the co-signature of a third-party       │
│  guarantor (employer, attending physician, first-degree relative,  │
│  or other authorised individual). The guarantor must vouch for     │
│  the applicant's condition, not for any third party's condition:   │
│  Guarantor name __________________________                         │
│  Qualification __________________   Signature __________________   │
│                                                                    │
│  § 7. ATTACHMENTS / Allegati                                       │
│  ☐ Medical certificate    ☐ Valid ISEE                            │
│  ☐ DSM-5 diagnosis        ☐ Identity document                     │
│  ☐ Other: _____________________________________                    │
│                                                                    │
│  Place and date ______________  Applicant signature _________      │
│                                                                    │
│  ─────────────────────────────────────────────────────────────     │
│  SPAZIO RISERVATO ALL'UFFICIO / OFFICE USE ONLY                    │
│  Protocollo n. ___________  Data ricezione __ / __ / ____          │
│  Esito istruttoria / Outcome:                                      │
│      ☐ Accolta / Accepted                                          │
│      ☐ Respinta / Rejected                                         │
│      ☐ Sospesa / Suspended                                         │
│  Termine procedimento: 60 giorni (art. 2, L. 241/1990)             │
│  Codice di Diniego / Denial code: ____________                     │
│  Funzionario responsabile ____________________   Firma _________   │
│                                                                    │
│  Informativa Privacy ex Reg. UE 2016/679: Personal data is         │
│  processed only for purposes connected to this procedure. Data     │
│  controller: Autorità Nazionale per la Regolazione del             │
│  Benessere Quotidiano. The applicant has rights of access under    │
│  Articles 15-22 of the Regulation.                                 │
└────────────────────────────────────────────────────────────────────┘
```

Margins: 18mm top/bottom/left/right.
Single column.
Horizontal rules: 0.5pt black, between sections only.
Field underlines: dashed 0.5pt.

## 6. Why each section does critical work


| §                              | Function in the artifact (revised framing)                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Applicant details           | Standard institutional opening. Establishes the genre as administrative-bureaucratic. Critically inert; everything depends on this looking real.                                                                                                                                                                                                                                                                                                                        |
| 2. Preliminary declaration     | The reference to D.P.R. 445/2000 (real Italian law on self-declarations) locates the form inside the actual Italian administrative apparatus. **The legitimacy graft.**                                                                                                                                                                                                                                                                                                 |
| 3. Structural conditions       | **The central refusal.** Forces the petitioner to render illness, caregiving, precarity, mental health, grief as administrative checkboxes with required documentation. This is *exactly* what Bevel, Opal, Finch do invisibly via context-blind metrics. Making it a paper form makes the operation visible. In the filled scenarios this section is filled differently for each applicant, demonstrating that the same form admits and denies different combinations. |
| 4. Justification for rest      | 400-character limit. Literalizes the **metric compression** mechanism: a complex life condition reduced to a comment-box.                                                                                                                                                                                                                                                                                                                                               |
| 5. Date requested              | "Half day" option exposes the absurdity of rest as a unit of measurable allocation.                                                                                                                                                                                                                                                                                                                                                                                     |
| 6. Co-signature                | The guarantor requirement is the most violent moment. The petitioner cannot vouch for their own need to rest. **Conditional rest legitimation made visible.** In the filled scenarios: Elena cannot provide a guarantor (freelancer, no employer); Davide provides a guarantor for the third party (his mother's doctor) and is denied for inadmissible co-signature; Anonymous does not provide one.                                                                   |
| 7. Attachments                 | Required documentation closes the loop: structural conditions must be evidenced to the state, not narrated.                                                                                                                                                                                                                                                                                                                                                             |
| Office use (with denial codes) | The 60-day processing time (real Italian administrative deadline, art. 2 L. 241/1990) means the form is structurally unable to deliver rest within the day requested. The denial codes (RESP-103, RESP-211, RESP-401) make denial the visible outcome. **The form is designed to fail at what it claims to do.**                                                                                                                                                        |


## 7. Production checklist

- Set up A4 master artboard in Figma or Illustrator, 18mm margins
- Load Titillium Web (Google Fonts)
- Design the ANRBQ seal (35mm circle, single muted blue)
- Lay out the seven sections per §5
- Insert the bilingual copy verbatim from §5
- Set dashed field rules at 0.5pt with 2-2 dash gap
- Apply warm off-white background (#FAF6EE) or leave white
- Add Marca da Bollo placeholder top-right (rectangle, light grey, "€16,00" inside)
- Add fabricated regulation reference in footer (e.g., "Reg. UE 2024/01X · L. 92/2024")
- Duplicate the master for three filled versions
- Insert applicant data from `artifact_permit_form_scenarios.md` into each version
- Mark "Respinta / Rejected" in the office-use box of each version (oxblood red, overprinted stamp)
- Add the appropriate denial code (RESP-103/24, RESP-211/24, RESP-401/24)
- Export each as 300dpi PDF (`permit-elena.pdf`, `permit-davide.pdf`, `permit-anonymous.pdf`) and 72dpi PNG
- Save the master Figma/InDesign source file alongside

## 8. Documentation for Chapter 4

The triptych belongs in:

- §4.4.1 hero figure: shot of the three forms laid out side-by-side, either physical on a desk or rendered as a grid figure. The triptych argument requires all three visible at once.
- §4.4.3 ecosystem map: small inset showing one form among the others (Bevel, Opal, Finch interfaces) to signal the visual register parallel
- §4.5 (Reading the Artifact Against the Benchmark): explicit reading of each scenario against the five mechanisms, using denial codes as the mapping (see scenarios file)

Photography variant for thesis figures, if physical artifacts are produced: the three forms laid out on a wooden desk, with a pen, a stamped envelope, and a folded newspaper visible. Side-light. The mise-en-scène signals "real office" not "design school." Photograph in your actual workspace if Milan is happening. Otherwise high-fidelity Photoshop composite, indistinguishable from photograph at the resolutions the thesis prints at.

The apartment installation (form blank on kitchen table among utility bills) is now a *separate*, later artifact. It uses a fourth, blank version of the master form. Out of scope for May 19.

## 9. Risk register

- **Risk: reads as parody.** Mitigation: every visual decision lifted from real Italian forms. Italian-language detail (D.P.R. 445/2000, L. 241/1990, Marca da Bollo) is not invented; real bureaucratic apparatus the form borrows from.
- **Risk: reads as too craft-y or designed.** Mitigation: no design moves. Body 8pt, Titillium throughout, dashed underlines, two-column office-use box. The form must feel ugly in a specifically governmental way.
- **Risk: English petitioner text on Italian framing feels inauthentic.** Mitigation: real Italian state forms aimed at non-Italian residents (Permesso di Soggiorno, Agenzia delle Entrate guidance) do exactly this. Italian institutional anchors carry the bureaucratic weight; English fields carry the petitioner address.
- **Risk: Italian readers find errors that break the spell.** Mitigation: have one Italian-fluent reader (a Politecnico classmate) check the Italian legal register before submission. The English text is checked by you.
- **Risk: denial codes feel arbitrary.** Mitigation: the three codes map directly to the three governance mechanisms from §3.4.4. The codes are not decoration; they are the form's argument made legible.

## 10. The three filled and denied scenarios

For the actual applicant data, see `artifact_permit_form_scenarios.md`. Each filled version uses the same master template, the same fields, the same fonts, the same layout. Only the input data and the denial code in the office-use box change.

Triptych argument:

- **Scenario 1 (Elena Marchetti, freelance designer):** denial code RESP-103/24, Missing Guarantor Co-signature. Position: eligible-but-un-vouchable. Critical force: shows that conditional rest legitimation requires a third party to vouch, which excludes freelance / gig workers by structure.
- **Scenario 2 (Davide Conti, public-sector employee):** denial code RESP-211/24, Inadmissible Co-signature. Position: care-as-rest-need. Critical force: the form requires the guarantor to vouch for the petitioner's condition, not the third party's. Caregiving exhaustion falls outside the legitimate-rest category.
- **Scenario 3 (Anonymous):** denial code RESP-401/24, Non-Structural Motivation. Position: refusal without justification. Critical force: the form has no category for unconditioned rest.

Mechanism mapping for §4.5:

- RESP-103 → conditional rest legitimation
- RESP-211 → structural erasure of context
- RESP-401 → metric compression / categorical refusal of unconditioned rest

