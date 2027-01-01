# Naga Industries website

Static site, no build step. Open `index.html` or serve the folder with any static server.

## Pages

| File            | Role                                                  |
|-----------------|-------------------------------------------------------|
| `index.html`    | Homepage, one screen a section: the carved-wall hero, the range (three product cards), LAKAN II (the black chapter), SIPAG I, DIWA and Baku, the cyan "Why Naga" statement, the compare table. The brand film section, its nav link and its footer link are removed for now (13 November 2026); restore them from git history |
| `sipag-i.html`  | NAGA SIPAG I, productivity laptop                     |
| `lakan-ii.html` | NAGA LAKAN II, gaming laptop                          |
| `diwa.html`     | NAGA DIWA, AI mini PC (Baku section with the Baku film) |
| `about.html`    | Company facts: the visible brand fact sheet (keep in step with `seo/brand-facts.md`) |
| `node.html`     | $NAGA rewards page, at `/node` ("Rewards" in the nav and footers), live since 12 November 2026. It was `naga.html` until 13 November 2026; `vercel.json` redirects the old address. Model, legal notes and open work: `docs/naga-token-model.md` |

## Build log (`dev.html`, at `/dev`)

A dated log of Naga Node and Baku tests on its own page (every link to it is `/dev`), newest first, with tabs for each track (`naga.js` 18). Every entry must be a test that was run, with the picture or film from that run in `assets/img/log/` or `assets/video/log/`; never a mock-up, a render or a planned result. An empty track says so. Update the date in the page's eyebrow with each entry.

## Naga Node and Baku (separate repository)

Naga Node (the app that puts a Naga machine on peaqOS, and the DePIN trial) and the Baku app live in the private repository `vibejedi/baku` since 20 December 2026, so an outside developer can audit them without the website. Baku is a Python Windows app; Naga Node stays JavaScript in its `naga-node/` folder, and Baku's Node and Rewards pages run it. Its `naga-node/README.md` lists what works and what peaq's docs change about the $NAGA model. From 1 to 20 December 2026 they lived in `vibejedi/naga-DePIN-Baku`, now a read-only record that also keeps Baku's earlier decisions (`baku/README.md`). The $NAGA business and legal notes stay here in `docs/`, on purpose. Naga Node's history up to commit `6ee09c5` is in this repository.

## Design system (read `.claude/skills/naga-design-system/SKILL.md` before touching visuals)

- Direction: two neutrals, one cyan, one type family, the product big, one black chapter per page. Layout, copy and motion follow the taste skill in `.claude/skills/design-taste-frontend` (tasteskill 2.5.1, MIT); its `NAGA.md` says what we take from it and what we leave out. Use it for any redesign or new page.
- Tokens live in `assets/css/naga.css` under `:root`. Never introduce a new color; use the tokens. Dark mode remaps the same tokens under `:root[data-theme="dark"]` (paper → void, ink → onvoid); `data-theme` is set before paint by the inline script in each page head and flipped by `.theme-btn` in the nav. Text on cyan uses `--on-cyan` so it stays dark in both themes. Never hard-code white or black backgrounds; use `--paper`, `--void` and friends.
- One accent: `--cyan` for fills and glow, `--cyan-link` for text links on white. No teal variants.
- One family: Outfit for headings and text, weights 400 and 500 only (never bold). Labels (`.eyebrow`) are 13px in sentence case, never uppercase or letter-spaced.
- Accent face Tilt Neon (`--font-accent`) for product names only: add `.nameplate` to a product-name heading or wrap the name in `span.nameplate` inside a headline; `.subnav .pname` and the compare header `.pn` already use it. One weight, so never bold it.
- One content edge: `.wrap` is 1280px wide and the nav, sub-nav and footer pad to the same two lines (`--edge`). Headings and text start on the left line; nothing is centred. The product stands big on the section's ground in `figure.stage`, never mid-size in a grey panel, and no picture has a caption.
- Copy is English for the export market: short headlines, tight tracking. Keep it short (owner, 14 November 2026: "too much text"): one or two sentences under a heading, and let the picture or the motion carry the rest. Disclosures on `/node` stay in full. Write it with `.claude/skills/stop-slop` (MIT): "we" and "you", active voice, real numbers and named things, no slogans, no stacked fragments, no "not X, it's Y", no adverbs, no em dashes. A heading names a thing; a button is a verb and an object. Product names (SIPAG, LAKAN, DIWA, Baku) and the brand motto SULONG stay Filipino; no other Tagalog. Prices come in two: pesos for the Philippines (VAT included) and a fixed USD price for everywhere else (`php` and `usd` in `store.json`); show both, never a converted figure. Numbers are the headline in spec tiles. No emoji as icons.
- Every page: `.nav` (fixed, 56px, opaque) and, on product pages, `.subnav` (sticky, Buy pill). Sections that are dark carry `data-nav-dark` so the nav flips.

## Design review skills (installed 18 November 2026)

Three review skills sit beside the taste skill in `.claude/skills/`. Use them to review any page or the Naga Node app before it ships; the Naga design system wins where they disagree.

- `impeccable/` (Apache 2.0): critique, audit, polish, harden playbooks, plus a rule detector run on demand with `DO_NOT_TRACK=1 npx impeccable detect <file or URL> --json`. Its scripts, hook and live mode are left out; `impeccable/NAGA.md` says why and lists the findings Naga accepts.
- `emil-design-eng/`, `review-animations/`, `remove-animations/`, `animation-performance/`, `break-ui/` (Emil Kowalski, MIT): motion standards and worst-case data tests.
- `web-interface-guidelines/` (Vercel, MIT): a pinned copy of the rules, so nothing is downloaded at review time.

Bookmarked, not installed (the owner's list of 18 November 2026; install at most one or two more, never all):
Anti UI Slop (uizze.com), Frontend Design (github.com/anthropics/skills), Hallmark (github.com/Nutlope/hallmark), Make Interfaces Feel Better (github.com/jakubkrehel/make-interfaces-feel-better), UI UX Pro Max (github.com/nextlevelbuilder/ui-ux-pro-max-skill), Stageshow (github.com/benjitaylor/skills). Already installed: Taste Skill (github.com/Leonxlnx/taste-skill).

## Brand files for print (`brand/`)

Print artwork that is not part of the website, kept out of the deploy by `.vercelignore`. `brand/lakan-ii-logo/` holds the LAKAN II box logo (19 December 2026): four colour versions as SVG, PDF and PNG, with its `README.md` and the `make.py` that draws it.

## Libraries (vendored in `assets/vendor/`, versions pinned in `package.json`)

| Library        | Used for                                                   |
|----------------|------------------------------------------------------------|
| lottie-web (light) | the wave mark in the nav, `assets/lottie/naga-wave.json` (draws once on load and on hover) |
| GSAP + ScrollTrigger | the scroll motion on every page (`assets/js/naga-motion.js`) and the promo film pages in `promo/` |
| three (module build) | the node network on the Rewards page, imported on demand by `naga-motion.js` |

Load order at the bottom of each page: lottie, gsap, ScrollTrigger, then `naga.js`, `naga-motion.js` and `naga-analytics.js` (product pages add `store-core.js` and `naga-store.js`). Never let a missing library hide content.

To bump a library: edit the version in `package.json`, run `npm install` and `npm run vendor`.

## Motion rules (rewritten 14 November 2026 on the owner's request: more motion, less text)

The site moves. `assets/js/naga-motion.js` (GSAP + ScrollTrigger, vendored) adds the scroll layer on every page, and Three.js draws one scene. The earlier "three places only" rule is retired.

- What the motion layer does: a cyan progress line under the nav (`.scroll-line`); product names (`h2.t-hero.nameplate`) arrive letter by letter; headings rise; blocks (cards, spec tiles, rows, table wraps, labels) arrive in a stagger; `figure.stage img` grows onto its stage on a scrub; heroes drift as they leave; spec numbers count up once; the fee bar builds share by share with counting figures, lands its keys, takes a pass of light, then dims the other shares when one is pointed at; a cyan line draws across each step and spec tile (`--draw`); gallery pictures wipe open; the winning compare cells get an underline; product cards lean toward the mouse; the footer wordmark slides in.
- Safety rules it keeps: CSS hides nothing, so a page is whole if GSAP fails to load. Every tween clears its inline styles. It skips `[data-enter]` heroes (they have their own entrance), closed `<details>` and `[hidden]`. Prices never animate. With `prefers-reduced-motion` the whole file does nothing.
- To animate a new kind of block, add its selector to the list in section 4 of `naga-motion.js`. Do not hide content in CSS.
- The hero still enters once on load: `data-enter`, `[data-enter-up]`, `[data-enter-media]`, with `html.m-enter` from the inline head script lifting after 900ms.
- `p[data-say]` (the homepage statement) lights up word by word (`naga.js` 16).
- Motion figures: `[data-motion]` blocks with a `.fig-pause` button (`naga.js` 17): `.flow` on `/node`, `.hz` on `lakan-ii.html`. A figure must be true and read whole when still.
- Three.js (`assets/vendor/three.module.min.js`, loaded on demand): the node network in the Rewards hero (`[data-node-net]`). It is abstract: points for laptops, cyan pulses for work. It pauses off screen, follows the theme, and the box is hidden without WebGL. Product visuals stay as renders: no 3D model of a laptop, and no invented product internals.
- Living sea: `naga.js` (13) puts a WebGL caustics canvas (`canvas.sea`) behind the first `.chapter.dark` of a page.
- The hover layer: buttons step 1px, links draw an underline, a linked card (`.pcard`) lifts 2px and its picture grows 3%.
- The hero film loops, so it has a round `.pause` button. Promo films: `figure.promo`. Only the Baku film is on the site; the product promos wait for b-roll rebuilt from accurate reference photos.
- Product visuals are transparent 16:9 WebP renders in `assets/img/products/`.

## Sound

Ambient music (`assets/audio/naga-ambient-bakunawa-night.mp3`, the 54 s Bakunawa Night loop from the Naga sound kit) plays quietly behind every page. Browsers block sound until a gesture, so `naga.js` (section 12) starts it on the first click, tap or key press; `.sound-btn` in the nav mutes it and the choice is remembered. It loops gaplessly with Web Audio, resumes where it left off on the next page, pauses in background tabs and ducks under any video playing with sound.

## Content status

LAKAN II specs and price are confirmed (Clevo V255RNN1 base, RTX 5070 8GB at 115W, 1TB PCIe SSD, 73Wh battery, 15.6" QHD 165Hz, ₱99,500 / US$1,499; changed 22 December 2026 from RTX 5060, 512GB, 53.35Wh and ₱99,900 international, with the Naga Karga backpack). SIPAG I specs and price are confirmed for the black restock (Clevo V740TU-2, 16GB DDR5-4800 as 2 × 8GB in both SO-DIMM slots, 512GB SSD, ₱49,900 / US$699 international). DIWA specs and prices are placeholders marked with `PLACEHOLDER SPECS` comments. Baku, Naga's own local LLM, ships on DIWA and is being built with the Machine.Fun ecosystem (project link https://machine.fun/project/J8RKZwmr8ol, on the homepage splash and the DIWA section). It has its own section (`diwa.html#baku`, mascot `assets/img/baku.webp`) plus a splash on the homepage built around `assets/img/baku-coding.webp` (Higgsfield render of Baku coding on a SIPAG I underwater); claims are limited to what is confirmed: it runs on the machine, keeps data private, works offline and speaks all languages. Socials (Facebook nagaindustries, Instagram nagaindustriesph) sit in every footer. Confirm with the product team before launch. DIWA has no price yet: it shows "Coming soon" and takes reservations only. Shipping is free in the Philippines and a $100 flat rate worldwide by DHL Express from Manila (3 to 14 days by zone). SIPAG I and LAKAN II images are Higgsfield renders built from the Clevo spec-sheet photos (real chassis, Naga wallpaper on screen, small flat-printed wordmark on the lid, as on the production lid); the DIWA image is still an AI concept render. Swap files at the same paths when photography exists. The b-roll clips and the LAKAN II, SIPAG I and DIWA promo films were judged inaccurate (the laptop designs do not match the real units); Naga is shooting reference photos, and the b-roll and product promos get rebuilt from them.

## $NAGA token (see `docs/naga-token-model.md`)

- `node.html` (naga.industries/node) is live on the owner's decision, without an SEC disclosure filing. Keep every $NAGA claim true today: label what is still in build, and switch nothing on in the order forms (`naga.enabled`) until it works.
- Positioning: $NAGA is the key to Naga Node (a bonded laptop takes paid bandwidth and computing work on peaqOS); perks come second. Earnings appear only as Naga's own estimate (about ₱1,000 a month for a SIPAG I and ₱1,500–1,800 for a LAKAN II, reached when Machine Rewards pay near their cap; ₱300–600 from bandwidth sharing alone), always labelled as an estimate with the power cost and "Profitability varies. You may receive as little as ₱0" beside it, and never called a return; peaq's US$0.50–3 a day figure stays out until peaq documents it. The launch thread is `docs/naga-launch-thread.md`. Never ask anyone to buy it; no price, chart or buy link anywhere.
- Fees and rewards (owner's decisions, 13 November 2026): the creator-fee split is directional, a plan that can change: today 15% Machine Rewards, 30% products, 50% team and marketing, 5% school fund (which starts at 100 machines on peaqOS). Wherever a share appears, say "directional" or "today we plan", never promise it, and date each change on the page. The earnings figures are "potential, at the cap", never "what we expect". Machine Rewards are paid in USDC; Naga converts the rewards share of its fees first. $NAGA trades against $MU, and the fees arrive in it: call $MU "a token that tracks Micron Technology's share price". Never say a laptop earns Micron stock or shares, never suggest Micron is a partner, and never say what the pair does to $NAGA's price.
- Wording rules: $NAGA unlocks perks; it is never an investment. Rewards are "for the work your machine does", shown as ranges with the electricity cost and "can be zero". Never promise a price, a return, yield, passive income or a machine that pays for itself. Staking gives access, not money.
- Fee split bar: `.split` (segments `.s-a/.s-b/.s-c` and the hollow `.s-d`, with inline `flex`) and `.split-key` (four keys; `.k-d` is the hollow dot for a milestone that is not running yet).

## SEO and analytics (see `seo/README.md`)

- Each page's head has a generated `<!-- seo -->` block (title, description, canonical, Open Graph, one JSON-LD `@graph`). Never edit it by hand: change `seo/site.json` (or prices in `store.json`) and run `npm run seo`, which also writes `sitemap.xml`, `robots.txt` and `llms.txt`. `npm test` fails if they are stale.
- Every page has a clean address with no `.html` (owner, 1 December 2026): `cleanUrls` in `vercel.json` serves `sipag-i.html` at `/sipag-i` and sends `/sipag-i.html` there with a permanent redirect. Canonicals, the sitemap and every internal link use the clean form: `/sipag-i`, `/lakan-ii#buy`, `/about#help`. Link to the homepage as `/`, never `index.html`. A new page needs no rewrite: add it to `seo/site.json` with `path: /<name>`, the footer and `seo/urls.txt`.
- Structured data must match visible text; a price goes into Product/Offer markup only when `priceConfirmed` is true in `store.json`.
- `assets/js/naga-analytics.js`: Vercel Web Analytics and GA4 (`GA4_ID`, empty = off) on naga.industries only, with AI assistant referrals tagged. Order forms carry an optional "How did you hear about Naga?" (`Core.HEARD`).
- SEO skills (RomeoSEO, MIT) are in `.claude/skills/`; use them for audits, schema, comparison pages and content QA.

## Store (pre-orders, Shopify, crypto, shipping)

- `assets/data/store.json` is the one source of truth: prices (`php` charged to Philippine addresses, `usd` to everyone else; the `naga` block holds the $NAGA holder discount, off until the token launches and only applied after server-side verification), DHL zones and lead times, Shopify Storefront settings, Privy app ID and the Solana USDC recipient. Empty values switch a feature off; the form then saves the order through `/api/preorder` instead. Never put secrets in it.
- `assets/js/store-core.js` (pricing, zones, validation) is shared by the browser and the server so quotes always match. `assets/js/naga-store.js` drives `form.order[data-order]` on each product page (pre-order on SIPAG I and LAKAN II, reservation on DIWA). Load order: naga.js, store-core.js, naga-store.js.
- Card: Shopify Storefront `cartCreate`, then redirect to Shopify checkout. Crypto: USDC on Solana through Privy (`assets/vendor/privy/`, built from `scripts/privy/` with `npm run build:privy`; loaded only when a visitor picks crypto). The payment memo is `naga:<order ref>`.
- `api/preorder.js` is a Vercel function: it re-validates and re-prices every order, verifies crypto payments on-chain (amount, recipient, memo, age) and records orders to `PREORDER_WEBHOOK_URL` and/or a Shopify draft order (`SHOPIFY_STORE_DOMAIN` + `SHOPIFY_ADMIN_TOKEN`). Without either it answers 503 and the page offers email. The quickest destination is a Google Sheet: `docs/preorder-sheet.md` has the script and the steps. While card checkout and crypto are not connected, the laptop forms hide the payment choices and say "No payment now".
- `npm test` runs the API tests (mocked network) and the Solana transfer test.

## Verifying

`node` + Playwright are available in cloud sessions. Serve the folder and screenshot at 1440 and 390 wide in both themes; check the console for errors and that `document.documentElement.scrollWidth` equals `clientWidth` (no horizontal scroll). Then run the taste skill's `copy-lint.mjs` on changed pages and its `assets/layout/check.mjs` on the homepage (commands in `.claude/skills/design-taste-frontend/NAGA.md`); the homepage must report no findings at 1440x900.
