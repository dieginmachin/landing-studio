# Hub de Contenido · funnel map (Dec 2, 2026)

Order: **opt-in → workshop ($47 USD) → upsell (6 semanas) → thank-you**. Each page's button goes to the next one.

| # | Page | What it is | Live demo | Source | Built page |
|---|---|---|---|---|---|
| 1 | Opt-in | Name + email, styled as the Hub's welcome. 25 seats + countdown, fixed bottom bar. Button → workshop | https://dieginmachin.github.io/landing-studio/demos/hub/optin.html | `src/optin.html` | `pages/optin.html` |
| 2 | Workshop (sales) | $47 USD setup workshop, every 2 weeks, **includes the Hub**. Live setup demo, 6-step agenda, 25 seats + countdown, 6-week preview. CTA → upsell | https://dieginmachin.github.io/landing-studio/demos/hub/workshop.html | `src/workshop.html` | `pages/workshop.html`, `pages/workshop.inline.html` |
| 3 | Upsell | 6-week program "Contenido que te trae clientes", $5,497 MXN (Hub included), week-by-week outline, DM outreach gift at the end, Hub-only $1,999 MXN, Module 2 ads teaser | https://dieginmachin.github.io/landing-studio/demos/hub/upsell.html | `src/index.html` | `pages/index.html`, `pages/inline.html` |
| 4 | Thank-you | Seat confirmed, check your email, prepare your Mac, next step (6 weeks) | https://dieginmachin.github.io/landing-studio/demos/hub/thankyou.html | `src/thankyou.html` | `pages/thankyou.html` |

Rebuild everything: `python3 build.py` (URLs for each step are at the top of `build.py`; swap for ClickFunnels URLs at launch).

## Rules baked in
- 25 seats per workshop. All shown as available (no fake "taken" seats).
- Workshop every 2 weeks. Registration closes Dec 8 2026 23:59 CDMX, then every 14 days (Dec 22, Jan 5, Jan 19...). Date text and countdown update by themselves.
- Prices: workshop $47 USD (includes Hub) · Hub only $1,999 MXN (DIY setup, no install session) · 6-week program $5,497 MXN (includes Hub) · gift for finishers: DM outreach to 10,000 ideal prospects/month (separate course, one-time individual setup, never sold) · Module 2 paid ads: teaser only.

## Ready
- All 4 pages designed, animated, tested at 1440 and 375 (no console errors, no sideways scroll), published.
- Copy only uses facts from the product (`FACTS.md`) and Diego's prices. Outline in `PROGRAMA.md`.

## Not done (needed to launch)
- **ClickFunnels:** funnel, products ($47 USD workshop, $5,497 MXN program, optional $1,999 MXN Hub), checkout on the workshop and upsell, opt-in form wiring (`%%SUBMIT%%` comment), test mode first.
- **Images on a CDN** pinned to a commit (workshop + upsell use `img/`).
- **Emails:** opt-in confirmation, seat confirmation + Hub download, workshop reminders, upsell follow-up.
- **Delivery:** where buyers download the Hub zip, and the access page.
- **Yellow on the pages:** workshop time and duration, guarantee (workshop + program), program session format.
- Pricing note: $47 USD (about $850-950 MXN) including the Hub is cheaper than Hub only at $1,999 MXN.
