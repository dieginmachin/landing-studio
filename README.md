# Landing Studio

High-motion landing pages and full funnels in your product's own brand, built by Claude Code.

**Site and live demos:** https://dieginmachin.github.io/landing-studio/

## Install (inside Claude Code)

```
/plugin marketplace add dieginmachin/landing-studio
```

```
/plugin install landing-studio@landing-studio
```

Restart Claude Code. Update later with `/plugin marketplace update landing-studio`.

## Use

Ask in plain words, or use the command:

```
/landing-studio:page ~/path/to/your/app
```

Examples:
- "Haz una landing con motion para mi app, usa sus pantallas para los visuales y un loading screen como el de la app."
- "Arma el funnel: opt-in, workshop de $47, upsell y thank you, con urgencia de 25 lugares."

## What it does

1. **Inspo from the product:** CSS tokens, fonts, icon, its own welcome animation, real screenshots of every screen in light and dark (headless Chrome). Your reference images become named moves, never copies.
2. **Sourced copy:** `OFFER.md` and `FACTS.md`; anything unconfirmed stays as a yellow placeholder. No invented numbers.
3. **Pages where everything moves:** loader from the product's intro, a hero sentence with inline glossy icons and a live clock, a drag board, a live HTML mockup that loops, a moving visual in every card, a visual offer card.
4. **Funnels:** conversational opt-in, urgency kit (N seats, live countdown that rolls every 2 weeks, fire, fixed bottom bar), workshop sales page, upsell, thank-you, each page linking to the next.
5. **QA:** 1440 and 375 px, no sideways scroll, no console errors, reduced motion.

Example funnel (Hub de Contenido): `plugins/landing-studio/skills/landing-studio/examples/content-hub/`.
