# Example: Hub de Contenido (Dec 2, 2026)

A Mac app that plans, writes and designs social posts. Sold as a 6-week program (Module 1: content that brings clients) with the app included; Module 2 (paid ads) teased.

| File | What |
|---|---|
| `index.v1.html` | First pass: the app's welcome as loader (shrinks into the hero window), real screenshots in a tilted Mac window, a tab tour with day/night switch, a fan of real slides, 7-question strip, bento, requirements, offer, FAQ. Calm and clean. |
| `index.v2.html` | After "more spicy, every card moves, mockups live": inline-icon hero with live clock, floating blurred objects, glass dock, drag board with grab hands, live looping Hoy mockup, 3 problem cards + 9 bento tiles each with a moving visual, 6-week offer card + blurred ads teaser. |
| `OFFER.md` | Strategy, ladder, objections. |
| `FACTS.md` | Every claim and its source; unknowns listed. |

## The full funnel (`funnel/`)

Built after v2, same brand, in this order: `optin.html` (conversational welcome, 25 seats, countdown, bottom bar) → `workshop.html` ($47 USD setup workshop: live setup mockup, agenda that ticks, solo vs workshop, ticket offer, 6-week preview) → `upsell.html` (v2 grown into the 6-week program: week-by-week timeline, gift box, Hub-only side card, ads teaser) → `thankyou.html`. `build.py` holds the step URLs and `fill()`; `FUNNEL.md` is the map; `PROGRAMA.md` the outline. Live demos: https://dieginmachin.github.io/landing-studio/demos/hub/

Images are not included (they were the owner's real screens and posts). Both pages expect:
- `img/light-<tab>.jpg` and `img/dark-<tab>.jpg` for tabs `inicio hoy semana notas memoria guia` (from `scripts/capture_app.mjs`)
- `img/lamina-1.jpg` … `lamina-5.jpg` (slides the product made)
- `%%ICON%%` = the app's SVG icon

Build: `python3 -I ../../scripts/build_inline.py index.v2.html --icon icon.svg --out pages`.

What changed from v1 to v2, in one line each:
- Screenshots → live HTML mockup that loops the core action.
- Static cards → a moving visual in every card (`references/motion-catalog.md`).
- One sans voice → sans UI + a chunky soft serif for statements.
- Product claim headline → a sentence with icons in it that knows the time.
- Price card → a visual program card with steps lighting up, plus a teaser for the next module.
