# Adequacy Receipt Machine — Specification

The Adequacy Receipt is NIL's only functional product. It exists across three forms in the thesis:

1. A live website where any visitor can press a button and download a receipt as PDF and PNG.
2. A minimal physical setup in a real environment, captured in the documentary, in which a thermal printer issues a receipt on button press.
3. A real thermal-printed receipt physically inserted into the printed thesis book on a designated spread.

This document specifies all three. It is informed by the receipt research findings: institutional mimicry with subtle subversion, tactile and ritual integrity, message specificity over generic positivity, design for secondary circulation, respectful restraint.

---

## 1. The receipt itself — final design

This is the artifact every form ultimately produces. Specification is locked here so that web, kiosk, and book-insert versions share the same visual identity.

### Layout

A single column of austere serif type, centered on a 58mm or 80mm thermal paper width, approximately 80–120mm tall depending on content. The paper is uncoated thermal stock with a slight cream tint if available, otherwise standard white thermal paper. No graphics. No logos other than the NIL wordmark.

Vertical hierarchy from top to bottom:

```
        N I L
   ─────────────
   Issued        Friday, 3 May, 14:27
   Serial        2026-05-A-00471

   You have already
   done enough today.

   ─────────────
   Signed, NIL
   Issued under NIL Bylaw §3.2
```

Spacing is generous. The single-line statement ("You have already done enough today.") is the typographic anchor and uses the largest type size on the receipt.

### Typography

A single serif typeface throughout. Recommended: a contemporary text serif with strong vertical proportion and generous x-height. Free candidates: GT Sectra, Tiempos Text, or open-source equivalents (Cormorant, Source Serif). The user picks during visual identity work; the spec accepts any serious serif from the same register.

No italic. No bold within the receipt body, except the central sentence may be slightly larger or set in a display-grade variant.

### Serial number format

`YYYY-MM-A-NNNNN`

Where:
- `YYYY` is the four-digit year
- `MM` is the two-digit month
- `A` is a single uppercase letter that increments per machine / per day boundary (A in May 2026, B in June 2026, etc., or randomized — the user's choice)
- `NNNNN` is a five-digit zero-padded sequence, randomized at generation rather than sequential. Randomized makes the receipts feel more like authentic certificates and less like tickets in a deli queue.

Example: `2026-05-A-00471`. Reads as bureaucratic. Looks like a permit number.

### Bylaw reference

The line "Issued under NIL Bylaw §3.2" appears on every receipt. The bylaw does not exist. The reference exists. This is the single piece of fictional bureaucratic apparatus the receipt carries. It functions as the institutional-mimicry move identified in the research: real authority documents always reference an underlying authority.

The bylaw section numbering varies across receipts to look organic. Variants: §3.2, §3.4, §4.1, §7, §11.6. None of them refer to a real document. The variation is for visual texture only.

### Receipt copy variants

The central sentence has 12 variants. The web button selects one at random per press. All variants conform to NIL voice rules: short, declarative, no second person plural, no motivational language. All address the singular *you*.

```
1.  You have already done enough today.
2.  Today did not require you to optimize.
3.  Adequate, as standard.
4.  This is a notice that nothing further is required.
5.  Today is complete.
6.  No additional input was needed.
7.  Your presence has been recorded as sufficient.
8.  This is the only confirmation that will be issued.
9.  The work today was met.
10. You may stop here.
11. The day was yours, and it counted.
12. No score is needed for what already exists.
```

Variant 11 is borderline — it has a small lyrical edge. If the user wants the brand more austere, drop it. Variant 8 is a recommended favorite for its self-referential quality. Variant 1 is the canonical default and appears as the primary copy on the website's `/receipt` landing page hero, with the random variation beginning only after the first press.

### Time and date format

The date format is European long-form: `Friday, 3 May, 14:27`. No year on the date line — the year already appears in the serial. Times use 24-hour format. The receipt does not include the location.

### Materials and dimensions

Thermal paper: 58mm width is the budget option. 80mm width is the recommendation if the user buys a thermal printer for the production phase. 80mm gives more breathing room for the typography. Both are standard widths and any thermal printer in the receipt-printer category supports them.

Length: the receipt should be cut to approximately 120mm. The thermal printer auto-cuts on completion.

---

## 2. Web spec

The website is built by the user. This section specifies what the site does, not how it is implemented in code.

### Domain and routes

The user has purchased a domain. Routing within that domain:

| Route | Page |
|---|---|
| `/` | Home (brand mark, mission excerpt, link to manifesto, link to receipt) |
| `/manifesto` | Full manifesto |
| `/products` | Empty product line photographed |
| `/about` | "Founded without an individual" statement |
| `/receipt` | The interactive receipt page |
| `/receipt/:serial` | Permalink for a specific issued receipt |
| `/contact` | Single email address |

The receipt page is the structural climax of the website. Everything else exists to make the receipt page feel located inside a credible brand, not floating as a standalone gimmick.

### `/receipt` page anatomy

The page has three states.

**State 1 — Initial.** A near-empty page. NIL wordmark at top. A single sentence:

> Press once to receive your adequacy.

Below the sentence, a single button. The button is large, simple, unstyled to the point of austerity. Black border on white. The label on the button: `ISSUE`.

No form fields. No email capture. No "select your situation." Nothing else on the page.

**State 2 — Issuing.** On press, a brief loading state. ~1.2 seconds. The page shows: "Your adequacy is being issued." This delay is deliberate. The research finding was clear: the act of waiting matters. The receipt should not appear instantly. It should arrive.

**State 3 — Issued.** The receipt renders on screen as if it has just been printed. The visual rendering matches the printed receipt design exactly — same typography, same layout, same content.

Two download links appear below the rendered receipt:
- `Download as PDF`
- `Download as PNG (square, for social)`

A small permalink:
- `Permalink: nil.[domain]/receipt/2026-05-A-00471`

No sharing buttons (that would import optimization-engagement logic NIL refuses). The permalink is a passive URL the visitor can copy if they want. Most won't.

After the receipt is rendered, the page does not invite a second press. Below the rendered receipt, on a new line:

> Issued. Adequacy does not renew.
> [Return home]

The "Adequacy does not renew" line is the brand's structural refusal of re-engagement loops. The home link is the only other action available.

If the visitor refreshes or revisits `/receipt`, they receive a new randomized receipt with a new serial. The brand does not police multi-issuance. It does, however, refuse to celebrate it.

### Receipt generation backend

A single serverless function (or Edge function) generates the PDF and PNG. Inputs: current timestamp, randomized serial, randomized copy variant, randomized bylaw reference. Outputs: a PDF file at ~200 KB, a PNG at 1080×1080 (square crop optimized for social sharing) at ~150 KB.

The function does not log the generated receipt to a database. The permalink is generated by encoding the serial + timestamp into the URL, allowing the receipt to be regenerated on-the-fly when requested. NIL does not store who issued what.

This is a critical brand-integrity choice: the system does not track. The system does not know. The system cannot retrieve a "history of your adequacy receipts" because no such history exists. The system's amnesia is an explicit critical move that should be mentioned on the `/receipt` page in small type:

> NIL does not record issuance.
> No history exists.

### Hosting

Static files plus serverless function. Vercel, Netlify, or Cloudflare Pages all suffice. Cost: free tier sufficient for thesis defense traffic.

### Build budget

If the user builds the site themselves: ~3 working days for a simple but precise static site with the receipt-issuing function. The receipt PDF/PNG generator is ~1 day of focused work using a PDF library (e.g., `pdfkit` for Node, or HTML-to-PDF via Puppeteer serverless).

If the user wants to outsource the build: this brief is sufficient for any front-end developer to estimate.

---

## 3. Physical setup for documentary

A minimal kiosk in a real environment, used only for documentary capture. Total budget: ~$60–150 in materials.

### Materials list

| Item | Estimate | Notes |
|---|---|---|
| 80mm thermal printer | $40–60 | Look for ESC/POS printers; many compatible with Arduino/Pi |
| Arduino UNO + button + cables | $30 | Or any microcontroller |
| 80mm thermal paper roll (~30m) | $5 | Several rolls for testing and final inserts |
| NIL signage print (A3 or larger, mounted on foam-core) | $20 | Local print shop |
| Optional: oak or walnut wood plate for printer to sit on | $20 | Aesthetic upgrade, optional |
| Cables, tape, blu-tack | $5 | |
| **Total** | **~$120 baseline** | |

### Setup configuration

A small clean desk or wall-mounted surface. The thermal printer sits flat. A single physical button next to the printer, wired through the Arduino. The button is large, simple, mechanical — no labels on the button itself. The label is above on a small printed card: `ISSUE`. A second small card next to the printer reads: `NIL`. Above the desk, the larger NIL signage is mounted — A3-or-larger, single color print on white card stock or foam.

Lighting: natural side light if possible. The documentary captures the setup in soft, near-monochromatic conditions consistent with the Off-White / Dieter Rams aesthetic territory.

### Code on the Arduino

The Arduino's job is simple: when the button is pressed, send a print command to the thermal printer with the receipt content. The print job mirrors the web receipt exactly — same typography constraints, same content variants, same serial format.

For the documentary, the receipt copy can be pre-loaded with a single specific variant (e.g., variant 1: "You have already done enough today.") to ensure consistency across multiple takes. Or the documentary can capture the randomization with multiple takes showing different variants.

### Capturing the interaction in the documentary

Three camera positions are recommended:

1. **Wide static** — the desk in environment, framed at a slight distance. The Refusenik enters the frame, presses the button, takes the receipt, exits. A single take, no cuts. This becomes the structural anchor shot of the encounter sequence.
2. **Close on the printer** — the receipt printing in real time. The mechanical sound of the thermal printer is captured in audio. This is the ritual integrity shot.
3. **Close on hands** — the Refusenik's hand reaching, pressing, tearing the receipt off, holding it briefly, folding it, pocketing it. No face in frame.

These three shots edited together produce the encounter sequence in the documentary. Length: ~45–75 seconds total in the cut.

### Disassembly after filming

The thermal printer + Arduino survives as a working object. The user keeps it. It can be reactivated for the defense if a live demo is desired (though the plan currently uses the live website for the live demo, not the kiosk). The signage may be retained for photo essay use or discarded.

---

## 4. Printed thesis insert

Real thermal-printed receipts inserted into the printed book.

### Insert design

A single thermal receipt physically inserted on a designated spread of Chapter 4. The spread is otherwise mostly empty: a quote or a short caption on the verso, the receipt insert tipped or loose-laid on the recto.

The receipt is approximately 80 × 120mm. It can be:

- **Tipped in** with a small dot of removable adhesive on the top edge, allowing the receipt to be lifted slightly by the reader. This is the recommended approach for tactile engagement.
- **Loose-inserted** between two pages, secured by a glassine sleeve or a paper band. Higher tactile commitment but more production-fragile.
- **Mounted in a die-cut window** on the page, where the receipt shows through a precision rectangle cut into the page. Highest craft register; highest production cost.

Recommendation: **tipped in on a single dot of adhesive at the top edge**, treated as a real document the reader can hold up. The verso page contains a single line in small type:

> The reader is welcome to take this.

This invitation is consistent with NIL's posture: NIL gives the receipt away, does not track who took it, does not require it to be returned. The thesis copy with the receipt removed is still intact; the absence becomes its own evidence of circulation.

### Production logistics

For ~5–10 thesis copies (user's copy, archive, supervisor, committee, plus extras), a print run of 50 receipts on real thermal stock is sufficient. The receipts can be:

- Generated and printed via the Arduino + thermal printer setup during a single afternoon production session in W5.
- All carrying unique serials (the randomization in the Arduino code ensures variety automatically).
- Hand-trimmed if the auto-cut produces inconsistent edges.

Storage between production and binding: flat in an envelope, away from heat (thermal paper darkens with heat). Insertion happens at binding time or by hand after binding.

### Note on permanence

Thermal paper fades. Over years, the print darkens, contrasts shift, and eventually the message becomes less legible. This is not a flaw. The fading is consistent with NIL's stated philosophy in the manifesto: *"The paper is paper, and it fades, because the confirmation does not need to be permanent. You will find adequacy again tomorrow without us."* For the printed thesis copies, the fading happens over the years following submission, and the thesis becomes a small archive of fading confirmations. This is the thesis's tactile contribution to the critique.

A note about this fading should appear in the book layout, on the spread that hosts the receipt insert, in small type below the receipt:

> This paper will fade. The confirmation does not need to be
> permanent. (NIL)

---

## 5. Application of the five design principles

For traceability, here is how the five research-derived principles apply across all three forms.

### Principle 1 — Institutional mimicry with subtle subversion

- **Web:** "Issued under NIL Bylaw §3.2" line. Serial number format reads as a permit. The amnesia disclaimer ("NIL does not record issuance") inverts the institutional norm.
- **Kiosk:** Signage uses brand-mark typography. The thermal printer itself is a quasi-bureaucratic object historically associated with transactions and proof.
- **Insert:** The "issued" framing on the verso. The serial visible on the receipt looks like real bureaucratic numbering.

### Principle 2 — Tactile and ritual integrity

- **Web:** The 1.2s delay before issuance. The receipt does not appear instantly. The phrase "Press once to receive your adequacy" implies ritual rather than transaction.
- **Kiosk:** The mechanical sound of the printer, the warmth of thermal paper, the tear-off motion. All captured in close-up audio and visual.
- **Insert:** The tactile lift of the tipped-in receipt. The reader's hand engaging with the paper, not with a screen.

### Principle 3 — Message specificity over generic positivity

- **Web:** Every receipt carries timestamp, day name, serial — never generic. Random copy variant ensures that the receipt feels like a captured moment, not a slogan.
- **Kiosk:** Same content rules; live timestamps from the Arduino's RTC if equipped, or pre-set per shoot.
- **Insert:** Each printed receipt has a unique serial. The text variant can be selected for tone fit per spread.

### Principle 4 — Design for secondary circulation

- **Web:** PNG download is square, social-share-formatted at 1080×1080. The permalink is shareable but contains no tracking. The receipt is photogenic.
- **Kiosk:** The receipt photographs well in close-up, captured in the documentary, can be screen-grabbed.
- **Insert:** The reader is invited to take the receipt. Its removal from the book is part of its life.

### Principle 5 — Respectful restraint

- **Web:** No animation flourishes. No celebratory toasts. No "you did it!" The page after issuance is quiet.
- **Kiosk:** No screens. No display. Only the printer, the button, and the signage.
- **Insert:** A single dot of adhesive. No die-cut, no foil, no embellishment beyond the receipt itself.

---

## 6. End-to-end test protocol

When everything is built (end of W3 for web, end of W4 for kiosk + inserts), run this test:

1. Visit the live URL. Press the button. Verify a receipt is produced with correct typography, valid serial, valid timestamp.
2. Download the PDF. Print it on regular paper. Compare to the thermal-printed receipt from the kiosk. Visual identity should match.
3. Take a thermal-printed receipt from the kiosk run. Insert it into a sample bound page. Verify insertion method and that the receipt is visible and removable cleanly.
4. Hand the sample to a stranger (a friend not familiar with the project). Without context, ask them what they think the receipt is. Their first answer is a calibration: if they say "an art piece" or "a parody" — too obvious. If they say "a gift card" or "a permit" or "a record" — calibrated correctly. If they say "what is this?" — also acceptable; the question is the work's effect.

If the stranger test fails (the artifact reads as obvious parody or as decorative), adjustments to typography or copy are made before the W5 batch printing.

---

## 7. Decisions to make

Before the kiosk is built and the website goes live:

- **Domain:** Confirm the URL the user has purchased and which path serves the receipt page. Plan assumes `[domain]/receipt`.
- **Default copy variant:** which of the 12 variants to use as the static example on the home page hero. Recommendation: variant 1 ("You have already done enough today.") for canonical consistency with the manifesto.
- **Insert method:** tipped-in (recommended), loose-inserted, or die-cut window.
- **Thermal paper width:** 80mm (recommended for typography generosity) or 58mm (cheaper, more austere).
- **Whether the kiosk survives the documentary** as a working object usable at the defense for live demo as well, or whether the live web demo replaces the kiosk demo at the defense.

These decisions inform the production timeline in W3–W5.
