# QA and gotchas

## Every build

1. `python3 -I scripts/build_inline.py src/index.html --icon <icon.svg> --out pages`
2. Serve: `cd pages && python3 -m http.server 4848 --bind 127.0.0.1` (browser panes often can't open `file://`).
3. Loader: `sessionStorage.clear(); location.reload()` and watch it once. Then `sessionStorage.setItem('hub-ld','1')` (or your key) to skip it while checking the rest.
4. At 1440×900 and 375×812, for each section: scroll to it, wait 2-3 s, screenshot. Check:
   - `document.documentElement.scrollWidth === innerWidth` (no horizontal scroll)
   - no console errors
   - every scene is moving (two screenshots a second apart differ)
   - nothing overlaps the dock or the headline in a way that hides text
5. `prefers-reduced-motion`: loader gone, everything visible.
6. Before calling it done, grep for leftovers: `%%ICON%%` in pages/, `img/` count in `index.inline.html` should be 0.

## Gotchas found so far

- **`width`/`height` attributes + `aspect-ratio`:** an `<img width="1600" height="1000">` with CSS `width:100%` keeps the attribute height (1000 px tall on a phone). Add `height:auto`.
- **`flex:1` on `span` stretches icon spans.** Rules like `.input span{flex:1}` also hit `<span class="gi">` and turn the icon into a long bar. Use `span:not(.gi)`.
- **Responsive positions must be computed at runtime.** Reading `innerWidth` once at script start gave desktop positions on a phone in an emulated pane. Choose spot lists from the container's `clientWidth`, and again on `resize` and at the start of each loop step.
- **Reveal transitions look washed out in throttled panes.** Screenshots from a hidden or background browser pane catch `.rv` elements mid-fade (whole sections look grey). Wait, screenshot again, or check `getComputedStyle(el).opacity` before "fixing" it.
- **`scroll-behavior:smooth` + `scrollIntoView` in tests:** the screenshot can land mid-scroll (blank). Set `document.documentElement.style.scrollBehavior='auto'` in the test.
- **A Write after a shell edit fails** ("file modified since read"): read the file again first, or keep a copy (`src/index.v1.html`) before the redesign.
- **Animated reveals on a scaled mockup:** compute cursor targets with `getBoundingClientRect()` divided by the scale, or the cursor misses on small screens.
- **Inline images in JS:** `build_inline.py` replaces only quoted literals like `'img/x.jpg'`. Keep paths literal in JS arrays; don't build them with string concatenation (`'img/'+name+'.jpg'`).
- **SVG `<use>` sprite** must be in the same document (artifacts and CF pages block external sprites).
- **Duplicate gradient ids** when the same icon SVG is inlined several times are fine, as long as the first copy is never `display:none`. If the loader holds the first copy and is removed, the next copy resolves the ids.
- **Private artifact links:** teammates can't open them unless shared. For handoff, send `inline.html` files.
- **Cross-artifact links must use `target="_blank" rel="noopener"`.** An artifact can't navigate itself to another artifact; a plain link does nothing or breaks.
- **An animation that replaces the entry animation must not leave the base at `scale(0)`.** If seats pop in with `transform:scale(0)` as the base style and a later class swaps the animation (`.ola`), the seat snaps back to invisible. Keep the base `transform` normal and put the `scale(0)` in the entry keyframe with `animation-fill-mode:both` (`@keyframes asiento{from{transform:scale(0)}to{transform:scale(1)}}`).
- **A fixed element outside the container needs its own trigger.** The bottom countdown bar is a sibling of the hero, so `.hero.on .barra-cd` never matches. Put the trigger class on `<body>` (`body.arriba .barra-cd`).
- **Headless panes only advance animations while screenshotting.** In a hidden/headless browser pane, CSS animations and timers barely move between tool calls; a frame can look stuck mid-animation. Take two screenshots or read computed styles before assuming a bug.
