---
title: Refusenik ecosystem — artifact register index
purpose: >-
  Per the May 26 supervision, each artifact spec declares which of Margherita's
  three registers it occupies. This index aggregates those declarations,
  records mixed-register cases, and reports which register the Refusenik
  ecosystem reads as in aggregate.
source_specs: writings/*_spec.md, writings/*_buildable.md
date: 2026-05-27
---

# Artifact register index

## Margherita's three registers

The May 26 supervision named three registers an artifact can occupy. The
distinction is hers, in her vocabulary:

1. **Functional artifact** — does a thing, is used.
2. **Communication / information artifact** — carries an argument; needs
   reading.
3. **Art / expression of feeling** — intention is legible without storytelling;
   does not require explanation.

The third register is the strictest. If a viewer has to be told what the
artifact means before it lands, it is not art in this sense; it is
information.

## Per-artifact register declarations

| File | Register | One-line rationale |
|---|---|---|
| [artifact_nil_brand_spec.md](artifact_nil_brand_spec.md) | information | A3 brand spread whose critical force is in the manifesto, mission, and ad copy. |
| [artifact_permit_form_spec.md](artifact_permit_form_spec.md) | functional | Imitates the working state-document genre; must read as authentic paperwork before suspicion arrives. |
| [artifact_permit_form_scenarios.md](artifact_permit_form_scenarios.md) | functional | Source-of-truth for the three filled-and-denied variants; inherits the form's procedural reading. |
| [nil_spread_buildable.md](nil_spread_buildable.md) | information | Buildable layout for the NIL spread; copy carries the argument. |
| [nil_manifesto_print_buildable.md](nil_manifesto_print_buildable.md) | information | Foldout manifesto; the artifact is the text in stanza order. |
| [nil_site_buildable.md](nil_site_buildable.md) | information | One-page brand site whose force is in the copy and in the visible absence of nav and checkout. |
| [refusenik_card_apartment_spec.md](refusenik_card_apartment_spec.md) | information (mixed) | Card with text declarations (information) plus apartment still (art); see mixed-register note. |
| [refusenik_card_buildable.md](refusenik_card_buildable.md) | information | Card back declarations read against the empty front zones. |
| [refusenik_poster_spec.md](refusenik_poster_spec.md) | art | One declarative line in public space; no explanation, no logo, no URL. |
| [receipt_machine_buildable.md](receipt_machine_buildable.md) | information (mixed) | A3 documentary spread (information) of a kiosk (functional) that prints single-line receipts (art); see mixed-register note. |
| [journey_map_refusenik_spec.md](journey_map_refusenik_spec.md) | information | Swimlane map carrying an argument; requires lane and diptych reading. |
| [journey_map_governed_spec.md](journey_map_governed_spec.md) | information | Swimlane map carrying an argument that each stage is structured by one of the five §3.4.4 mechanisms. |

## Mixed-register notes

### refusenik_card_apartment_spec.md — information primary, art secondary

The file specifies two distinct artifacts under one cover. Part A (the
membership card) carries text declarations on the back (NIL is not a wellness
product. / NIL is a position. / This card is carried, not used. / Already
enough.) and refuses functional credentialing through its empty front zones.
The card is read, not used; its meaning depends on reading the declaration
block and registering the absences. That is information.

Part B (the apartment still) is a single photographic or rendered image of
the apartment installation. The image is intended to land without a caption.
No legend is added, no copy is mounted on the wall in the still, no
explanatory text accompanies the image. Per Margherita's distinction (art
needs no explanation) the apartment still sits in the art register. Splitting
the file into two specs is a future option; for now the secondary art
register is declared here.

### receipt_machine_buildable.md — information primary, functional and art secondary

The file's deliverable is an A3 documentary spread for the Adequacy Receipt
Machine. The spread carries an argument and requires reading the receipt
copy, the interaction labels, and the serial and bylaw conventions. That is
information.

Two secondary registers are present in what the spread documents. The
kiosk itself is functional: a thermal printer plus a single mechanical
button that issues a printed receipt on press. It does a thing, is used.
The receipt that the kiosk prints carries one second-person sentence
(You have already done enough today.) plus a serial and a bylaw line.
That sentence does not require an argument to land. It sits in the art
register, in the strict sense Margherita named.

The spread is the artifact under construction in this file; the kiosk and the
receipt sit inside it as documented objects. Hence the primary register is
information.

## Ecosystem-level register

Of twelve artifact files, nine declare information primary, two declare
functional primary, and one declares art primary. The two mixed-register
files both centre on information with secondary functional or art presences.
The ecosystem therefore reads, in aggregate, as an information register set:
the Refusenik ecosystem advances an argument and asks to be read.

The functional register is present in the absorbed permits (and their
scenarios source), which work by imitating state paperwork so closely that
the imitation is the critique. The art register is present in the
public-space poster, which works by holding a single line in a single medium
without explanation. These two registers operate at the edges of the
ecosystem; the centre is information. This is consistent with the §4.4.1
framing of the Refusenik as a designed argument, not a product line and not
an art object.
