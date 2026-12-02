# Building the whole funnel

One page is rarely the job. The Hub de Contenido run (Dec 2, 2026) shipped four pages in the same brand, each pushing to the next. Sources in `examples/content-hub/funnel/`, map in its `FUNNEL.md`.

## Page types and order

```
opt-in  →  low-ticket workshop (sales)  →  upsell (the program)  →  thank-you
 free        $47 USD, includes the app       $5,497 MXN, 6 weeks     seat confirmed, next step
```

| Page | Job | Its CTA goes to |
|---|---|---|
| Opt-in | Name + email, urgency (seats + countdown) | the workshop |
| Workshop (sales) | Sell the small, concrete thing: "we set it up with you, live" | the upsell (after checkout) |
| Upsell | The program; a cheaper side option; a teaser for what's next | the thank-you |
| Thank-you | Confirm, set expectations (check email, prepare your Mac), one next step | the upsell or program |

Rules:
- **Every page has exactly one next step.** Secondary links only scroll within the page.
- **Same brand, same moves** across pages (glossy icons, sky, display serif, dock/countdown bar), so the funnel feels like one product.
- **URLs live in one place**: the top of `build.py`. Pages use placeholders; `fill()` replaces them. Swap preview URLs for ClickFunnels URLs at launch and rebuild. Template: `assets/snippets/build_funnel.py`.

| Placeholder | Becomes |
|---|---|
| `%%ICON%%` | the product's SVG icon |
| `%%WORKSHOP_URL%%` | step 2 |
| `%%UPSELL_URL%%` (alias `%%SALES_URL%%`) | step 3 |
| `%%THANKS_URL%%` | step 4 |
| `%%SUBMIT%%` (a comment) | where the ClickFunnels form wiring goes |
| `%%CHECKOUT%%` (a comment) | where the CF checkout goes |

- Previews are artifacts, which can't navigate in place: every cross-page link needs `target="_blank" rel="noopener"`. Pass state forward in the query (`?n=Nombre`) so the next page can greet by name.

## Opt-in: a conversation, styled as the product's welcome

The product already has a welcome ("Hola." → "¿Cómo te llamas?"). The opt-in *is* that welcome:

1. Sky opens, icon + rings, "Hola." letter by letter, one line of context, the name field.
2. Enter name → the step slides out → "Mucho gusto, {Nombre}." (letters again) → email field.
3. Valid email → "Listo, {Nombre}." + full-screen confetti + chips of what's coming + one button to the next step.
4. Three dots show the step. Bad input shakes the field (`.mal` keyframes), never an alert.
5. Below the fold: 3 cards with moving visuals and a final CTA that scrolls back up and focuses the right field.

Success copy is honest: say what happens next ("te escribimos a tu correo"), not that a spot is confirmed if it isn't. Nothing is submitted in previews; leave `// %%SUBMIT%%` where the form wiring goes.

## Urgency kit (honest scarcity)

`assets/snippets/urgency-kit.html`. Parts:

- **Seats:** N clickable tiles (25 in the Hub run). All show as available; **never fake "taken" seats.** Hover shows "Lugar 7 · disponible"; click picks it (white); after sign-up it turns green with the person's initial and the copy says when it's confirmed. A wave runs across the seats every ~4 s.
- **Countdown:** days/hours/min/sec tiles that tick (`.tic` micro-bounce only when a digit changes).
- **Fire:** a glossy flame icon with a flicker keyframe plus 4 sparks rising.
- **Fixed bottom bar:** flame, "Siguiente workshop · Cierra el …", the countdown, one hot button. It slides up after the hero intro and tucks away while the hero form or the offer is on screen (IntersectionObserver adds `.fuera`).
- **Recurring cadence:** `proximoCierre()` returns the first close date, then every 14 days after it, so the page never goes stale. Every `.fechaCierre` text is filled from that date with `toLocaleDateString('es-MX',{day:'numeric',month:'long',timeZone:'America/Mexico_City'})`.
- **Closed state:** if the deadline passes, `.cerrado` greys the seats and clock and all copy switches to "Inscripciones cerradas" with a waitlist line.

## Workshop sales page moves

- **Live setup mockup** (`workshop.html`, LIVE SETUP): one looping scene that shows the promise end to end: a Terminal running the install checks line by line (✓ Node, ✓ Chrome, ✓ Claude Code…) → the app's welcome ("Hola.", a name typing) → the onboarding questions with the real AI waits (10 s, 20 s, 1 min shown as progress) → the first piece published with confetti.
- **Agenda that ticks on scroll:** 6 steps; each one checks itself as it crosses the middle of the screen, and a line fills down the list.
- **Solo vs en el workshop:** two columns. Alone = the honest list of what can go wrong (installs, permissions, "where do I paste this"); with = done live, same session. Each row animates in.
- **Ticket-style offer:** the price card looks like a ticket (perforated edge, stub with the date and seat count), with the countdown and seats inside.
- **Upsell preview:** a section showing the 6 weeks as a teaser ("lo que sigue"), so the upsell isn't a surprise.

## Upsell page moves

- **Week-by-week timeline:** a vertical line that fills as you scroll; each week has its title, 2-3 outcomes and its own tiny moving visual.
- **Gift box:** a lid that opens when the box enters the screen and a counter that counts up to the gift's number (Hub: DM outreach to 10,000 prospects/month for finishers). Only facts the owner gave.
- **Side card for the cheaper option:** "Solo el Hub" with what you give up (DIY install, no session), with its own looping visual (an install log).
- **Teaser card** for the next module (blurred ad mockup, "Muy pronto").

## Thank-you

Big confirmation in the product's voice ("Listo, {Nombre}.") with the name from `?n=`, three next steps as cards (check your email, prepare your Mac with the 4 requirements, the date), and one card for the next offer.

## Handoff rule

After every output (a new page, a new version, a fix someone asked for):
1. Rebuild with `build.py` and publish the artifacts.
2. Send the teammate who reviews the **self-contained HTML files** (`*.inline.html` or pages without images) in a Slack DM, since artifact links are private.
3. Add a 2-4 line status: what changed, what is still yellow, what you need from them.
