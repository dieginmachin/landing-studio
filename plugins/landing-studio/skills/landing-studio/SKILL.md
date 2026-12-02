---
name: landing-studio
description: Design and build high-motion funnel pages (opt-in, workshop sales page, upsell, thank-you) or a single landing page for a product, in the product's own brand. Gathers inspiration and brand from the product itself (CSS tokens, fonts, icon, real screenshots of every screen in light and dark, its own welcome animation) plus the reference images the user shares, writes sourced copy, then builds a single-file page where every card moves, the hero talks in a sentence with inline glossy icons, a loader recreates the product's own intro, the app mockup is live HTML that loops, and the offer is a visual card. Use when someone asks for a landing page, LP, sales page, opt-in page or product page "with motion", "animated", "spicy", "like this inspo", "use the product for the visuals", "make a loading screen like the app", or wants a funnel page designed before it goes into ClickFunnels. Works with funnel-studio (phases 3 to 5) or on its own.
---

# Landing Studio

The design half of Funnel Studio, distilled from the Hub de Contenido run (Dec 2, 2026): a Mac app sales page that went from a calm screenshot page (v1) to a page where everything moves (v2) in one afternoon. Both versions are in `examples/content-hub/`.

The bar: **the product sells itself on the page.** Use its real screens, its real colours, its real intro. Every card has a moving visual. Mockups are live HTML, never a static screenshot pretending to be the hero.

## 0. Before you design

1. **Find the product.** An app folder, a repo, a running local URL, a zip in Downloads. Read its README/CLAUDE.md for facts.
2. **Brand from the product, not from guesses.** See `references/inspo.md`:
   - tokens: colours, radius, shadows, easing from its CSS (`:root` vars), light and dark
   - fonts it ships (use the Google Fonts version if it is one; never redistribute licensed fonts)
   - its icon (inline the SVG)
   - its welcome / onboarding / loading animation (this becomes the page loader)
3. **Capture every screen.** `scripts/capture_app.mjs` drives headless Chrome over CDP: clicks each tab, switches light/dark, writes PNGs at DPR 2, and freezes intro frames (`?t=`) if the intro supports it. Convert to JPEG ~1600 px wide (`sips` on macOS, or any tool) into `src/img/`.
4. **Collect the user's inspo.** When they share reference images, name the *move*, not the look: "big chunky serif + white task cards with grab-hand cursors", "a sentence with inline glossy 3D icons and a live clock". Copy the move into the product's brand. Never copy the reference's background, brand or assets.
5. **Facts.** `OFFER.md` (strategy, ladder, who, big idea, objections) and `FACTS.md` (every claim with its source). Anything not sourced stays a yellow `<mark class="ph">` on the page: price, guarantee, curriculum, testimonials. Never invent numbers or results. No em dashes. Write in the product's language.

## 1. The page (single file)

Work in `src/index.html` with `%%ICON%%` where the product icon goes and images at `img/<name>.jpg` as literal strings. Sections, in order (adapt, don't pad):

| # | Section | The move | Reference |
|---|---|---|---|
| 0 | Loader | The product's own intro, compressed to ~4.5 s, once per session, skippable | `references/design-moves.md#loader` |
| 1 | Hero | A sentence with inline glossy icons, words lighting up in order, a live clock/greeting, blurred floating 3D objects, the product's sky/background | `#hero` |
| 2 | Board | Huge display serif + draggable task cards; a ghost grab-hand moves them on a loop; visitors can drag too | `#drag-board` |
| 3 | Live app | The key screen rebuilt in HTML, scaled to fit, looping the core action (type, click, publish, celebrate) | `#live-mockup` |
| 4 | Problem | 3 cards, each with its own moving visual | `references/motion-catalog.md` |
| 5 | Features bento | Each tile = one feature + one moving visual | `motion-catalog.md` |
| 6 | Requirements | Honest list with glossy icons | |
| 7 | Offer | One visual card (program steps lighting up + progress, includes chips, price, CTA) + a blurred teaser card for what's next | `#offer-card` |
| 8 | FAQ | Facts only | |

Plus a fixed glass **dock** (3 links) that slides in after the loader and hides on the offer.

Rules that make it feel premium:
- **Every card moves.** If a card has no visual, it doesn't ship. Pick from `motion-catalog.md`.
- **Scenes run only while visible** (IntersectionObserver), loop with `async` + `await espera()`, and stop when off screen. Pattern: `assets/snippets/scene.js`.
- **One icon system.** `assets/snippets/glossy-icons.css` + an SVG `<symbol>` sprite. Same tiles in the hero, cards, chips, offer.
- **Two type voices max:** the product's UI font for UI and body, one display face for statements (Fraunces with `SOFT 100` for the chunky look).
- **Tokens on `:root`, dark mode** under `@media (prefers-color-scheme:dark)` guarded by `:root:not([data-theme="light"])` and again under `:root[data-theme="dark"]`.
- **Reduced motion:** loader off, reveals visible, durations ~0.
- Phone width works: 16 px gutters, no horizontal scroll, positions computed at runtime.

## 2. Build and QA

```bash
python3 -I scripts/build_inline.py src/index.html --icon path/to/icon.svg --out pages
```
Writes `pages/index.html` (relative `img/`, copied next to it, for hosting/CDN) and `pages/index.inline.html` (images base64-inlined: one file for the artifact preview and for Slack/email handoff). Keep v1 when you redesign (`src/index.v1.html`).

QA, every time (`references/qa.md`):
1. Serve `pages/` locally (`python3 -m http.server`) and open it in a browser pane.
2. Watch the loader once (clear `sessionStorage`), then reload with it skipped.
3. Check each section at **1440×900** and **375×812**: `document.documentElement.scrollWidth === innerWidth`, no console errors, every scene animating.
4. Read the gotchas list before calling it done.

## 3. The whole funnel

Usually the job is four pages in one brand: **opt-in → low-ticket workshop (sales) → upsell → thank-you**, each with one CTA to the next step. Read `references/funnel.md` before starting. In short:
- URLs live at the top of `build.py`; pages use `%%WORKSHOP_URL%%`, `%%UPSELL_URL%%`, `%%THANKS_URL%%`, `%%ICON%%`, filled by `fill()` (template: `assets/snippets/build_funnel.py`). Cross-artifact links need `target="_blank"`.
- The opt-in is a conversation styled as the product's own welcome ("Hola." → name → "Mucho gusto, {nombre}." → email → success + confetti), with honest success copy.
- Urgency is honest: N clickable seats (none faked as taken), a live countdown, a recurring close date every 14 days, a fixed bottom bar, an automatic "Inscripciones cerradas" state (`assets/snippets/urgency-kit.html`).
- Workshop page: a live setup mockup (Terminal checks → the app's welcome → first piece published), an agenda that ticks on scroll, "solo vs en el workshop", a ticket-style offer, a preview of the upsell.
- Upsell: a week-by-week timeline whose line fills on scroll, a gift box that opens and counts, a side card for the cheaper option, a teaser for what's next.

## 4. Ship

- Publish `pages/*.inline.html` (or the image-free pages) as artifacts (private by default; say so when someone else needs to see it).
- **After every output, hand off:** send the reviewing teammate the self-contained HTML files in a Slack DM plus a 2-4 line status (what changed, what's still yellow, what you need). Artifact links are private.
- Into ClickFunnels: hand back to funnel-studio phase 6. Images go to a CDN pinned to a commit (never `@main`); the page keeps relative paths until then. Swap the URLs at the top of `build.py` and rebuild.
- Update the funnel's `HANDOFF.md` and `FUNNEL.md` (the map: order, preview links, prices, what's not done).

## Files

| Path | What |
|---|---|
| `references/inspo.md` | Gathering brand and inspo from the product and the user's references |
| `references/design-moves.md` | Loader, hero, floating objects, dock, drag board, live mockup, offer + teaser, with code |
| `references/motion-catalog.md` | 12 small looping visuals for cards, and how to pick |
| `references/funnel.md` | Page types and order, URL placeholders, conversational opt-in, urgency kit, workshop and upsell moves, thank-you, handoff rule |
| `references/qa.md` | QA steps and the gotchas found so far |
| `assets/snippets/` | `glossy-icons.css`, `icons.svg` sprite, `scene.js`, `loader.html`, `drag-board.html`, `urgency-kit.html`, `build_funnel.py` |
| `scripts/capture_app.mjs` | Headless Chrome screenshots of every tab, light and dark, plus intro frames |
| `scripts/build_inline.py` | one page: `src/index.html` → `pages/index.html` + `pages/index.inline.html` |
| `examples/content-hub/` | v1 (calm, screenshots) and v2 (everything moves) sources, OFFER.md, FACTS.md |
| `examples/content-hub/funnel/` | The full funnel: `optin.html`, `workshop.html`, `upsell.html`, `thankyou.html`, `build.py`, `FUNNEL.md`, `PROGRAMA.md` |
