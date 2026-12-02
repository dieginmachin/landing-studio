# Gathering brand and inspiration

Good motion pages start from the product's own materials. Spend the first 15 minutes here; it saves hours of guessing.

## 1. Read the product

Look for, in this order:

| What | Where it usually is | What you take |
|---|---|---|
| Facts | README, LEEME, CLAUDE.md, onboarding copy, settings screens | Every claim for `FACTS.md`, with its file as the source |
| Tokens | the main CSS (`:root{--...}`), a `theme`/`tokens` file, Tailwind config | colours (light + dark), radius, shadows, easing curves, the "sky"/background gradient |
| Fonts | `fonts.css`, `@font-face`, `<link>` to Google Fonts | the UI family. Use Google Fonts when it is one; licensed fonts stay out of public pages |
| Icon | `icon.svg`, `public/`, app bundle `icon-1024.png` | inline the SVG as `%%ICON%%` |
| Intro | `welcome.html`, onboarding, splash, `bienvenida.html`, Lottie | timing, easing, the shapes; it becomes the loader |
| Real output | what the product makes (images, carousels, PDFs, exports) | proof visuals: "this was made by the product, as is" |

Write a 5-line brand note in `OFFER.md` or `HANDOFF.md`: palette, fonts, radius, motion feel, one line on voice.

## 2. Capture every screen

```bash
node scripts/capture_app.mjs --url http://127.0.0.1:4747/ --out shots \
  --tabs '[data-tab="inicio"]' '[data-tab="hoy"]' '[data-tab="semana"]' \
  --themes light dark --frames 'http://127.0.0.1:4747/bienvenida.html?t=1.5' 'http://127.0.0.1:4747/bienvenida.html?t=5'
```

- Needs Node 22+ (global `WebSocket`) and Google Chrome. Runs headless; nothing opens.
- `--tabs` are CSS selectors clicked in order (one screenshot each). Omit for a single shot.
- `--themes` sets `document.documentElement.dataset.theme` before each set. If the app stores its theme elsewhere, pass `--theme-js 'localStorage.theme="%s"'`.
- `--frames` captures extra URLs as-is (frozen intro frames, other pages).
- Output: `<theme>-<n|label>.png` at 1440×900, DPR 2. Then convert: `sips -s format jpeg -s formatOptions 78 --resampleWidth 1600 in.png --out src/img/x.jpg`.
- Use the real data only if it is the owner's own. Otherwise make a demo profile first.

## 3. The user's references

When the user shares inspiration (Dribbble shots, other sites):

1. Name the move in one line each. From the Hub run:
   - "Giant soft serif statement, white task cards floating over it, cartoon grab-hand cursors moving them."
   - "A sentence where nouns are inline glossy 3D icons, a live time in the sentence, out-of-focus 3D objects at the edges, a dark glass pill bar at the bottom."
2. Map each move to the product: what are *its* task cards? what nouns in *its* sentence become icons?
3. Keep the product's background and palette. The user said "not the BG" for a reason: references give moves, the product gives the look.
4. Check `brand/visual-library/` (if the workspace has one) for approved directions to mix.

## 4. Strategy in one breath

Before writing copy, write this in `OFFER.md`:
- **Who**, **big idea** (one headline), **mechanism** (why it works), **objections** and where each is answered on the page.
- The ladder: what is sold now, what is teased next (a teaser card is fine; never sell what doesn't exist).
- What is unknown → yellow on the page.
