---
title: NIL one-page site, buildable mock
purpose: Convert the Day 4 stretch in plan_may19.md and the cross-reference in artifact_nil_brand_spec.md §13 into a single static HTML page that a developer can ship in 2–4 hours on Vercel free tier. Layout document only. Brand voice and copy are not re-authored here; everything traces to chapter4_nil_brand.md and artifact_nil_brand_spec.md by section number.
source of truth: writings/artifact_nil_brand_spec.md and writings/chapter4_nil_brand.md
deliverable: one static index.html + style.css + one product image, deployed to Vercel free tier at a confirmed domain
turnaround: 2 hours (cuts applied) to 4 hours (full build)
register: information
register_rationale: >
  A one-page brand site whose critical force is in its copy (page title, meta
  description, hero caption, the inert add-to-bag) and in the visible absence of
  nav, journey, and checkout flow. The reader has to read the copy and notice
  what is missing for the argument to land. Not functional in the commerce sense
  (the button does nothing) and not art (intention requires reading the copy).
---

# NIL one-page site buildable mock

## 1. Canvas, breakpoints, and route

Single page at `/`. The original brand brief in `chapter4_nil_brand.md` §7 Surface 1 lists `/`, `/manifesto`, `/products`, `/about`, `/receipt`, `/contact`. The immediate deliverable collapses to one route per `plan_may19.md` Day 4 ("one-page static site, one product, one 'add to bag' button that does nothing") and `artifact_nil_brand_spec.md` §13. The other routes are deferred and out of scope here.

Desktop reference 1440 wide, mobile reference 375 wide. 12-column grid on desktop, 24 px gutter, 64 px outer margin (Aesop and Le Labo register). Single-column on mobile, 24 px outer margin. Vertical rhythm 8 px baseline.

- Domain: `[USER ACTION: confirm domain]`. Spec default per `artifact_nil_brand_spec.md` §13 is `nil.shop`.
- Page title (verbatim): `NIL`
- Meta description (≤155 chars, NIL voice, drawn from §8 mission): `NIL ships only the container. The completing is yours to refuse.` (62 chars.)
- Favicon: 32 × 32 PNG, warm-white #F8F4ED square, soot-black #1A1A18 `NIL` set in Helvetica Neue Light, letterspaced +200, optically centred.
- Background: warm white #F8F4ED across the whole page. No reversed sections (per `artifact_nil_brand_spec.md` §4).

## 2. Element placement plan

The page is a single vertical stack. On desktop it can collapse the hero zone into a two-column layout (image left, caption-and-button right), but only if time allows. Default plan is one column on both viewports; this matches the brand's refusal of journey-building. Coordinates are px from top-left of the viewport, used to indicate vertical order and approximate row.

| # | Zone | Content | Source | Desktop coordinates (px) | Mobile reflow | Type spec | Notes |
|---|------|---------|--------|--------------------------|---------------|-----------|-------|
| 1 | Header | `NIL` logotype, no nav | `chapter4_nil_brand.md` §1, §4 voice and §7 Surface 1 (refusal of journey-building); `artifact_nil_brand_spec.md` §4 | x: 64–1376, y: 64–144 | x: 24–351, y: 32–88 | Helvetica Neue Light, 32 px desktop / 24 px mobile, letter-spacing +0.2 em, soot black #1A1A18, centred horizontally | No nav links, no hamburger, no skip-link. Logotype is text, not image, so it scales without raster. |
| 2 | Hero image | One product render: NIL Box, three-quarter view, lid ajar | `artifact_nil_brand_spec.md` §9 (NIL Box gift-grade flagship at €40), §11 mockup 1 | x: 320–1120, y: 200–800 | x: 24–351, y: 120–447 (square aspect) | n/a (raster image) | Reuse the NIL Box three-quarter render produced for `nil_spread_buildable.md` asset #4. 1600 px wide at minimum, 2× retina. Background warm white #F8F4ED to match the page. |
| 3 | Product caption | Product name and price on one line | `artifact_nil_brand_spec.md` §9 NIL Box: "Boîte NIL", price €40 | x: 320–1120, y: 832–880 | x: 24–351, y: 471–519 | Helvetica Neue Regular, 14 px desktop / 13 px mobile, 1 em leading, soot black, centred. Product name in Garamond Premier Pro Italic per §6 axiom 8 ("Italics on product names"). | Format: `NIL Box · €40`. The italic applies only to "NIL Box". |
| 4 | Add to bag button | Single inert button | `artifact_nil_brand_spec.md` §13 verbatim | x: 632–808 (176 px wide), y: 912–960 (48 px tall) | x: 24–351 (full-width), y: 551–599 | Helvetica Neue Regular, 12 px, all caps, letter-spacing +0.1 em, soot black on warm white, 1 px soot black border, no border-radius | Label verbatim: `Add to bag`. Button does nothing. On click, background flips to cool grey #C8C5BE for 200 ms, then returns. No cart, no modal, no toast. See §4. |
| 5 | Manifesto excerpt | First three lines of `artifact_nil_brand_spec.md` §7 manifesto | `artifact_nil_brand_spec.md` §7 (shorter manifesto, fits the page rhythm; the §3 long-form manifesto in `chapter4_nil_brand.md` is 450 words and is deferred to `/manifesto` if that page is ever built) | x: 320–1120, y: 1024–1280 | x: 24–351, y: 663–999 | Helvetica Neue Regular, 16 px desktop / 15 px mobile, 1.5 em leading, soot black, left-aligned, ragged right | Verbatim from §7. See MANIFESTO_EXCERPT in §3 below. |
| 6 | Mission paragraph | Mission, verbatim §8 | `artifact_nil_brand_spec.md` §8 | x: 320–1120, y: 1344–1664 | x: 24–351, y: 1063–1495 | Helvetica Neue Regular, 14 px desktop / 13 px mobile, 1.5 em leading, soot black, left-aligned, ragged right | Verbatim from §8. See MISSION_PARAGRAPH in §3 below. |
| 7 | Footer, legal line | Single centred line | `artifact_nil_brand_spec.md` §10 ad footer line (also matches §9 NIL Box back-of-lid line) | x: 320–1120, y: 1760–1800 | x: 24–351, y: 1559–1607 | Helvetica Neue Light, 11 px desktop / 11 px mobile, +0.05 em tracking, cool grey #C8C5BE, centred | Verbatim. See FOOTER_LEGAL in §3 below. |
| 8 | Footer, contact email | Single `mailto:` link, no form, no phone | `chapter4_nil_brand.md` §7 Surface 1 `/contact` ("A single email address. No form. No phone. No live chat.") | x: 320–1120, y: 1816–1856 | x: 24–351, y: 1623–1671 | Helvetica Neue Light, 11 px, cool grey #C8C5BE, centred, underline on hover only | `[USER ACTION: confirm email address.]` Suggested format: `studio@nil.shop` or whichever inbox the user holds. |

Eight zones. Within the 8–12 zone band.

## 3. Copy blocks

Every block is keyed by ID. Paste verbatim into the HTML element indicated by zone number in §2. Character counts include spaces but exclude the line break itself.

### SITE_LOGO
- Zone 1, source `chapter4_nil_brand.md` §1, `artifact_nil_brand_spec.md` §4.
- Characters: 3.

```
NIL
```

### PRODUCT_NAME
- Zone 3, source `artifact_nil_brand_spec.md` §9 NIL Box label, French variant.
- The product label in §9 is "NIL Box / *Boîte NIL*". Use the English form on the site for legibility, italicised per §6 axiom 8.
- Characters: 7.

```
NIL Box
```

### PRODUCT_PRICE
- Zone 3, source `artifact_nil_brand_spec.md` §9 NIL Box price.
- Characters: 3.

```
€40
```

Composed line (rendered in Zone 3): `*NIL Box* · €40` where the italic span covers only the product name.

### ADD_TO_BAG_LABEL
- Zone 4, source `artifact_nil_brand_spec.md` §13 verbatim ("one 'add to bag' button. The button does nothing.").
- Characters: 10. All caps applied via CSS `text-transform`, not in the source string.

```
Add to bag
```

### MANIFESTO_EXCERPT
- Zone 5, source `artifact_nil_brand_spec.md` §7 manifesto verbatim, all three stanzas.
- The shorter §7 manifesto is used in full because it fits the single-page rhythm. The longer §3 manifesto in `chapter4_nil_brand.md` is reserved for a future `/manifesto` route per `chapter4_nil_brand.md` §7 Surface 1, and is out of scope here.
- Characters: 215 (matches the spread copy block).
- Line breaks preserved exactly as in `artifact_nil_brand_spec.md` §7.

```
NIL is a wellness studio that produces nothing.

Our research is conducted, our recipes considered,
our packaging designed. We then ship the packaging
without contents.

The empty box, the empty envelope, the silent
subscription. These are NIL's products. The act
of opening them is the practice.
```

### MISSION_PARAGRAPH
- Zone 6, source `artifact_nil_brand_spec.md` §8 verbatim.
- Characters: 295.
- Line breaks preserved exactly as in §8. On the web they will reflow with viewport width; the line breaks below are advisory only and should be set as a single paragraph in HTML.

```
NIL was founded in Milan in 2026 on the recognition that the wellness industry sells the same proposition in different containers: you are insufficient, our product completes you. NIL rejects this proposition. NIL ships only the container. The completing is yours to refuse.
```

### FOOTER_LEGAL
- Zone 7, source `artifact_nil_brand_spec.md` §10 footer line verbatim (also matches §9 NIL Box back-of-lid closing line).
- Characters: 64.

```
Made in Italy. NIL is not a wellness product; NIL is a position.
```

### CONTACT_EMAIL
- Zone 8, source `chapter4_nil_brand.md` §7 Surface 1 `/contact` ("A single email address. No form. No phone. No live chat.").
- `[USER ACTION: confirm email address.]` Placeholder: `studio@nil.shop`. Rendered as a `mailto:` link with the same string as visible label.

```
studio@nil.shop
```

## 4. Interaction spec

The site has effectively no interactivity. The brand's refusal of optimisation, tracking, and engagement language (per `chapter4_nil_brand.md` §3 manifesto, §4 voice, `artifact_nil_brand_spec.md` §6 axioms) extends into the interaction layer.

- No scroll-jacking. No parallax. No scroll-triggered animations. No reveal-on-scroll. No sticky header. The page scrolls like a static document.
- No cookie banner unless EU compliance forces one. If the user confirms no cookies and no analytics are set, the banner is unnecessary under GDPR ePrivacy. If forced (for example by a hosting-default cookie), the banner is one sentence in NIL voice. `[USER ACTION: author the single sentence if a banner becomes necessary.]`
- No analytics. `chapter4_nil_brand.md` §3 manifesto states: "We do not collect data. We do not track. We do not personalize." The site reflects this. No Google Analytics. No Plausible. No Vercel Web Analytics. No Hotjar. No Sentry. No third-party fonts loaded from a CDN that logs requests (Helvetica Neue must be self-hosted or system-stacked; see §5).
- Add to bag button: on click, the button's `background-color` flips from warm white to cool grey #C8C5BE for 200 ms via a CSS transition triggered by a class toggle, then returns. The button has no `href`, no form submission, no fetch, no console log, no event sent anywhere. There is no cart state, no modal, no toast, no inventory check.
- No hover state that fakes interactivity beyond the colour change. Cursor remains `default`, not `pointer`. (This deviates from web convention deliberately; the brand refuses the conventional purchase flow.)
- Email link: `mailto:` only. No form. No reCAPTCHA. No newsletter modal on exit intent.
- No service worker. No PWA install prompt. No push notifications. No offline mode.
- No autofocus. No `prefetch`. No `dns-prefetch`. No preload of fonts beyond the two self-hosted weights.
- No `noscript` fallback needed because the page works without JS.

## 5. Tech stack and file layout

Static HTML, no framework, no build step. Hosted on Vercel free tier.

```
/
  index.html
  style.css
  assets/
    nil-box.webp        # primary, ~120 KB, 1600 px wide
    nil-box@2x.webp     # retina, ~240 KB, 3200 px wide (optional)
    nil-box.jpg         # JPEG fallback for older clients
    favicon.png         # 32 × 32
    favicon.svg         # vector logotype (optional)
  robots.txt
```

- `index.html`: one file, ~80 lines including head metadata.
- `style.css`: one file, ~150 lines. Includes CSS reset, three colour custom properties (`--warm-white: #F8F4ED;`, `--soot-black: #1A1A18;`, `--cool-grey: #C8C5BE;`), one media query at 768 px for the mobile reflow, font face declaration if Helvetica Neue is self-hosted.
- Fonts: two options.
  - (a) System font stack: `font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;` — no font load, zero third-party requests, acceptable for the brand register because Helvetica Neue ships with macOS and iOS, with Arial as a near-substitute on other systems. Recommended.
  - (b) Self-host two `.woff2` files (Helvetica Neue Light, Helvetica Neue Regular) under `assets/fonts/`. Requires a valid Helvetica Neue license; `[USER ACTION: confirm license]`. Adds ~60 KB transfer.
- JavaScript: two options.
  - (a) No JS at all. The Add to bag button uses CSS `:active` pseudo-class to flash cool grey while the mouse button is held, then return. Limitation: the flash ends on mouse-up, not after 200 ms. Acceptable.
  - (b) One inline `<script>` of ≤10 lines that toggles a class for 200 ms on click. Example shape (do not literally use without review):
    ```
    document.querySelector('#bag').addEventListener('click', e => {
      e.currentTarget.classList.add('inert-flash');
      setTimeout(() => e.currentTarget.classList.remove('inert-flash'), 200);
    });
    ```
  Choose (a) for purity, (b) for the precise 200 ms feel.
- Hosting: Vercel free tier. Deploy from a GitHub repo or via the `vercel` CLI (`vercel --prod`). No serverless functions. No environment variables. Domain `[USER ACTION: confirm; default per spec is nil.shop]`. Vercel issues the TLS cert automatically.
- `robots.txt`: `Allow: /` for the home route, no sitemap. The brand is publicly visible but does not want a crawlable surface area beyond the single page. Single-page sites do not require a sitemap.
- No `sitemap.xml`. No `humans.txt`. No `security.txt` (unless `[USER ACTION]` wants to publish a contact for vulnerability reports, which would be consistent with the brand's institutional register).

## 6. Asset preparation checklist

Ordered list with hour estimates. Assumes the user has the source renders from the brand sheet build already.

1. **NIL Box render (three-quarter view).** Reuse the render produced as asset #4 in `nil_spread_buildable.md` §4. Export at 1600 px wide, WebP at quality 80 (~120 KB) and JPG fallback at quality 85 (~180 KB). Background already warm white #F8F4ED. **0.25 h** marginal cost (export only).
2. **Favicon.** Generate a 32 × 32 PNG of the soot-black `NIL` logotype on warm white. Optional: an SVG version for modern browsers. **0.25 h.**
3. **OG image.** 1200 × 630 PNG, warm white background, soot-black `NIL` logotype centred. Used only for social link previews. Drop entirely if `[USER ACTION]` declines to confirm. **0.25 h.**
4. **Robots.txt.** Two lines. **0 h** marginal cost.

Total: ~0.75 h. The site assumes assets from the brand sheet exist. If they do not, refer to `nil_spread_buildable.md` §4 asset #4 (NIL Box three-quarter render, 1.5 h render time).

## 7. Production order

Build in this exact order. Each step assumes the previous step is complete.

1. **HTML scaffold.** Create `index.html`. Add `<!DOCTYPE html>`, `<html lang="en">`, head with title `NIL`, meta description from §1, favicon link, viewport meta, charset utf-8. No analytics tags, no font CDN links.
2. **CSS reset and type styles.** Create `style.css`. Apply a minimal reset (margin/padding zero, box-sizing border-box). Set body to warm-white background, soot-black text, Helvetica Neue stack. Define three custom properties for the palette.
3. **Grid.** Set body `max-width: 1440px`, centred, with 64 px outer margin. Use CSS Grid or flex for the vertical stack. Mobile: `max-width: 100%`, 24 px outer margin.
4. **Header.** Place SITE_LOGO inside a `<header>`, centred, per Zone 1 spec.
5. **Hero image.** Place the NIL Box render inside a `<figure>` or plain `<img>` with alt text per §8 anti-goals (no SEO alt). Alt text: `NIL Box, lid ajar.` (verbatim caption per the §10 ad image description in `artifact_nil_brand_spec.md`).
6. **Product caption.** Place PRODUCT_NAME (italic span) and PRODUCT_PRICE on one line, separated by ` · `.
7. **Add to bag button.** Place a `<button id="bag" type="button">` with ADD_TO_BAG_LABEL, no form, no `onclick` attribute. Apply CSS per Zone 4. Add either the CSS `:active` flash or the 10-line JS class toggle per §5.
8. **Manifesto block.** Place MANIFESTO_EXCERPT inside a `<section>` with class `manifesto`. Preserve the stanza breaks using `<p>` per stanza, with line breaks inside each stanza preserved via `<br>` or by letting the prose reflow.
9. **Mission block.** Place MISSION_PARAGRAPH inside a `<section>` with class `mission`, as a single `<p>`.
10. **Footer.** Place FOOTER_LEGAL inside a `<footer>` `<p>`. Below it, CONTACT_EMAIL as a `<a href="mailto:...">`.
11. **Mobile reflow.** Add a single `@media (max-width: 768px)` block that sets outer margin to 24 px and rescales type per Zone specs in §2.
12. **QA pass.** Open `index.html` locally. Check: only three colours render; no bold weights; no satire markers; no nav; logotype renders correctly; button click flashes cool grey then returns; mailto opens the user's mail client; page passes Lighthouse with no analytics warnings (because there are none); no third-party requests in DevTools Network tab.
13. **Deploy.** `vercel --prod` or push to a GitHub repo connected to Vercel. Confirm domain DNS points to Vercel. Wait for TLS provisioning. Verify the live URL renders identically to local.

## 8. Anti-goals

These constraints are enforced by `chapter4_nil_brand.md` §4 voice, `artifact_nil_brand_spec.md` §6 axioms, and `artifact_nil_brand_spec.md` §13. Restated here so the QA pass at step 12 has a checklist.

- No nav. No breadcrumbs. No "shop" page. No cart page. No login. No account.
- No third-party scripts of any kind. No CDN fonts. No analytics.
- No cookies if avoidable. No cookie banner unless legally forced.
- No "Subscribe to our newsletter" anywhere. NIL does not have a newsletter; the only subscription is the empty NIL Envelope (`artifact_nil_brand_spec.md` §9), and that is not offered through the site.
- No imperatives in copy: "Discover more", "Shop now", "Learn more", "Find out", "Sign up", "Get started" are all forbidden per `artifact_nil_brand_spec.md` §6 axiom 4.
- No copy that names NIL as parody, conceptual art, critical design, or thesis project. Per `nil_spread_buildable.md` §6 anti-goals and `artifact_nil_brand_spec.md` §1 rule 1: NIL must read as a real brand at first glance.
- No reversed sections (white on dark). Warm white is the only background per `artifact_nil_brand_spec.md` §4.
- No expansion beyond the three declared colours.
- No bold weights. No drop caps. No ornament.
- No invented Pantone codes, font weights, packaging sizes, or pricing beyond what is in `artifact_nil_brand_spec.md` §3, §5, §9.
- No SEO content marketing. No "best wellness brand" meta keywords. No blog. No FAQ.
- No alt-text optimisation. Alt text matches the brand's captions, not search-engine prompts.

## 9. Cuts ladder

If the available build time collapses from 4 h to 2 h, drop in this order. Matches `plan_may19.md` scope cuts item 2 ("NIL one-page site (Day 4 stretch). Cuts 1 hour.").

1. **First cut: mobile-specific breakpoint.** Skip the `@media (max-width: 768px)` block. Let the page scale fluidly with `max-width: 100%` on body and percentage-based outer margin (`padding: 4vw`). Saves ~0.5 h of QA on a second viewport.
2. **Second cut: inert button animation.** Drop the 200 ms colour flash entirely. Use a flat button with no `:hover`, no `:active`, no JS. The button is visibly inert on click. This deepens the brand's refusal posture. Saves ~0.25 h of CSS or JS tuning.
3. **Third cut: mission paragraph.** Drop Zone 6 (MISSION_PARAGRAPH). Keep only the manifesto excerpt. The manifesto carries the brand's argument; the mission is redundant on a one-page site. Saves ~0.25 h of layout and ~3 vertical screens of reading on mobile.

After all three cuts the page contains: header (SITE_LOGO), hero image (NIL Box), product caption (PRODUCT_NAME · PRODUCT_PRICE), inert Add to bag button, manifesto excerpt, footer legal line, contact email. This is the floor. Below this the artifact does not read as a brand site and should not ship.

Floor build time: ~2 hours including deploy and DNS verification.

## 10. Confirmation criteria

The document is complete and the site is buildable when:

- A developer with `artifact_nil_brand_spec.md`, `chapter4_nil_brand.md` §7, and a Vercel account can build and deploy the page from §2, §3, and §5 of this document without further questions.
- Every text element on the page has a literal copy block above (SITE_LOGO through CONTACT_EMAIL), or is marked `[USER ACTION]` if the source documents do not supply the copy.
- The cuts ladder in §9 reduces the build to a 2 h floor while preserving brand legibility.
- The QA pass at step 12 of §7 finds no third-party scripts, no analytics, no nav, no cart, no satire markers, and no copy that names NIL as a thesis artifact.
- The Add to bag button has been clicked at least once on the deployed site and confirmed to do nothing.
