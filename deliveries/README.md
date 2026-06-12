# Friday delivery folder · 2026-06-05

Everything in this folder is ready to send to Margherita. Three PDFs to attach, one MD to copy-paste into your mail client as the email body.

## Files in this folder

| File | What | Attach to email |
|---|---|---|
| `may22-thesis-master.pdf` | 134 pages, 7.9 MB. Final manuscript. | yes |
| `artifact_outcomes.pdf` | 3 pages, 44 KB. Artifact explained beyond the chapter. | yes |
| `supervisor_responses.pdf` | 2 pages, 68 KB. Three short responses + three case studies. | yes |
| `artifact_portfolio.pdf` | 7 pages, 548 KB. Six artifacts at production grade. | yes |
| `defence-deck.pdf` | 12 slides. Export from Figma first (see below). | yes |
| `friday_email_draft.md` | Email source. Copy the body into your mail client. | no |
| `may22-documentary-storyboard.pdf` | Storyboard for the Refusenik documentary. | optional |
| `permit-elena.pdf` | Permit triptych, Elena scenario. | optional |
| `permit-davide.pdf` | Permit triptych, Davide scenario. | optional |
| `permit-anonym.pdf` | Permit triptych, anonymous scenario. | optional |

## Margherita's verdict on the manuscript

`DEFENSIBLE TO SEND · 0 critical · 0 high · 0 medium · 1 low (Oxford commas, judgment call)`

Run `python3 supervisor/supervisor.py --no-color writings/may22-master.md` from the repo root to verify.

## Pre-send checklist

- [ ] Skim `artifact_outcomes.pdf` once. Lock or revise.
- [ ] Skim `supervisor_responses.pdf` once. Lock or revise.
- [ ] Skim `artifact_portfolio.pdf` once. Six artifacts, one per page.
- [ ] Open Figma file `Dz0RE2QkwilgPSBR20HV5l`, page `final-presentation`. File → Export Frames to PDF. Save here as `defence-deck.pdf`.
- [ ] Open `friday_email_draft.md`. Copy the subject line. Copy the body. Paste into your mail client.
- [ ] Attach the five PDFs marked `yes` above.
- [ ] Send.

## What changed in today's package

- §5.5 closing reflection now surfaces all three locked phrases (*already enough*, *they do not need these apps*, *still enough*) as three short declarative sentences in the R4 voice.
- §5.1, §5.2, §5.3, §5.4 drafted.
- Three evidence-gap blocks converted to honest scope statements (§3.1.1, §3.2.1, References).
- Two figure-TBD blocks removed (§4.4.4.5 internal grids deferred to post-defence; §5 chapter opener dropped as optional).
- Supplementary docs cut by 62% (3,845 → 1,475 w), rendered em-dash-free, converted to PDF.
- Defence deck fixed: em-dashes stripped, slide 10 NIL product line updated to N2 spec (serum/tincture/candle/adaptogen/salt), slide 12 receipt content rebuilt to match locked N4 spec, slide 12 closing line now reads *"You are already enough."*

## How the supplementary PDFs were built

`build-supplementary.sh` at repo root builds `artifact_outcomes.pdf` and `supervisor_responses.pdf` (pandoc + weasyprint + `supplementary.css`).

The artifact portfolio is built separately:
`pandoc writings/artifact_portfolio.md --pdf-engine=weasyprint --css=portfolio.css --standalone -o deliveries/artifact_portfolio.pdf`
Source artifacts live in `deliveries/artifact-images/` and on the Figma `artifacts` page (file `Dz0RE2QkwilgPSBR20HV5l`). Re-export from Figma and rebuild to update.

All use the same Inter-on-white register as the thesis PDF.

## After Friday — artifact finalisation

The asset gaps named honestly in §4.4.4.5 (membership card, apartment render, NIL brand sheet, packaging photograph, manifesto print, public-space poster) and the NIL validation video named at §5.4 direction 3. Post-defence production work.
