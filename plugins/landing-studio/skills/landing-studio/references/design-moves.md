# Design moves

Each move below shipped in `examples/content-hub/index.v2.html`. Search that file for the class names to see the full code in context.

## Loader

Recreate the product's own intro, compressed to about 4.5 seconds. Hub version (`assets/snippets/loader.html`):

1. A light backdrop (`#e4eaec`) so the page never flashes behind.
2. A dark screen opens as a circle from the bottom: `clip-path:circle(0 at 50% 100%)` → `circle(150vmax ...)`, 1.25 s, `cubic-bezier(.6,0,.2,1)`.
3. The sky gradient fades in, a blurred radial "sun" rises from below, film grain on top (SVG `feTurbulence` data URI, `mix-blend-mode:overlay`).
4. The icon pops (blur 14px → 0, scale .5 → 1.4 → .62, moving up), two rings expand from it.
5. "Hola." letter by letter (`translateY(50px)`, blur → 0, 100 ms stagger), then one line ("Tu pieza de hoy ya está lista.") and a short progress bar.
6. Exit: `.ld.out .scr{clip-path:circle(0 at 50% 52%)}` closes into the centre while the page underneath starts its own entrance. Alternative used in v1: shrink with `clip-path:inset(...)` to the exact rect of the hero mockup, so the intro "becomes" the app window.
7. Once per session (`sessionStorage`, wrapped in try/catch), "Saltar" button + Esc, removed entirely under `prefers-reduced-motion`.

## Hero: a sentence with icons in it {#hero}

```html
<p class="saludo" id="saludo">¡Buenos días!</p>
<h1 class="frase" id="frase">
  <span class="t">Son las</span> <span class="gi reloj">…live clock svg…</span> <span class="t hora" id="hora">8:00</span>
  <span class="t">y tu</span> <span class="gi papel"><svg><use href="#i-doc"/></svg></span> <span class="t">post de</span> …
</h1>
```
- Words start at 30% white; each `.t` and `.gi` gets `.vivo` in order (140 ms apart) after the loader. Icons spring from `scale(0)` with a small rotation (`--r`).
- The clock is a white glossy tile with SVG hands rotated every second from `new Date()`. The greeting changes with the hour and names the weekday. Live = "the page knows it's you, now".
- Icon size `1.05em` so it scales with the type at any width.
- **Floating objects:** 4-5 large glossy tiles (the product icon, a flame, the platform icons) absolutely placed at the edges, `filter:blur(1.5-8px)` for depth, `animation:flota 9-12s` with different delays. Fade/scale in with `.ola` after the loader. Hide the smallest two on phones.
- **Dock:** fixed bottom-centre glass pill (`backdrop-filter:blur(18px) saturate(1.4)`), 3 links, the last one white = the CTA. Slides in with a spring after the loader; `IntersectionObserver` on the offer adds `.fuera` to tuck it away.

## Drag board {#drag-board}

The "big serif + cards + grab hands" move.

- Section in a mid-tone from the product palette (Hub: `#5d97a8`) with cream type (`#fbf5ea`).
- Headline: Fraunces 800, `font-variation-settings:"SOFT" 100,"WONK" 0,"opsz" 144`, `letter-spacing:-.035em`, `line-height:.92`, `clamp(76px,15vw,230px)`.
- 4 white cards absolutely positioned with `left:var(--x);top:var(--y)` in %, slight rotation, a checkbox circle, a glossy icon, a title, tag pills. Transitions on `left/top` 1.3 s.
- **Ghost hand loop** every ~3.5 s: show the open hand on a random card → swap to the closed hand + `.agarrada` (scale 1.05, rotate +3°, bigger shadow) → move card and hand to a free spot → release, toggle the checkbox. Two inline SVGs (open/closed glove, white fill, ink stroke).
- **Real dragging:** pointer events with `setPointerCapture`, clamp to the stage, write `--x/--y` in %. Stop the ghost loop on first touch; resume after 6 s idle.
- **Responsive spots:** keep two spot lists (desktop, mobile) and choose by the stage's `clientWidth` *at runtime and on resize*, not once at load (see qa.md).

Full code: `assets/snippets/drag-board.html`.

## Live mockup {#live-mockup}

Rebuild the product's key screen in HTML instead of showing a screenshot.

- Design it at a fixed size (Hub: 1120×680) and scale it to its container: `mk.style.transform='scale('+Math.min(1,w/1120)+')'` and set the wrapper height to `680*scale`. It stays pixel-perfect at every width.
- Copy the product's chrome: window dots, nav pills, the header, the card. Use real content from the product (a real post, its real slides).
- The loop (one async function, runs only while visible):
  1. the text types word by word with a caret,
  2. the visual cycles (carousel slides slide with dots),
  3. a fake cursor (SVG arrow, `transition:transform 1s`) moves to "Copy", click ripple, a toast drops in,
  4. moves to "Publish": button turns green, status chip flips, confetti burst (24 small rotated rectangles with random `--dx/--dy/--dr`), streak counter bumps with a spring,
  5. the piece slides out, the next one slides in. Reset counters at the start of each round.
- Cursor targets come from `getBoundingClientRect()` divided by the current scale.

## Offer card + teaser {#offer-card}

- Big card (about 60% width) in the product's sky gradient with a rising sun glow, the app icon floating top-right.
- Chip "Módulo 1 · Abierto", a display headline with one inline icon ("Contenido que te trae [target] clientes."), one paragraph.
- Steps (weeks/modules) as 6 glass tiles with glossy icons. They stagger in on reveal, then a loop highlights them one by one while a gradient progress bar fills (`transform:scaleX(var(--p))`).
- "Includes" as white chips with icons, then price + CTA separated by a hairline. Unknown price/guarantee/curriculum stay yellow.
- Teaser card next to it (dark): a blurred, slightly rotated mock of the next module (Hub: an ad with an animated gradient image and a chart line drawing itself), a fade to dark, a glossy icon, "Módulo 2", the name, one line, a dashed "Muy pronto" pill with a pulsing dot. No price, no promises.

## Glossy icons

`assets/snippets/glossy-icons.css` + `assets/snippets/icons.svg`. A tile is `<span class="gi li"><svg><use href="#i-li"/></svg></span>`; size with `--s` (em or px). Variants: `li x th ig fuego ok sol papel lila rosa oro reloj app`. Gradient fill, inner top highlight, bottom inner shade, soft drop shadow, a radial gloss in `::after`. Don't draw third-party logos in detail: simple glyphs on the platform colour read fine.

## Section headlines

Same display serif as the board, `clamp(46px,6.6vw,92px)`, short and punchy ("Es decidir.", "Copia. Publica. ✓ Listo.", "Seis semanas. Más clientes."). One inline glossy icon per headline at most.
