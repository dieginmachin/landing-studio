# Motion catalog: a moving visual for every card

Rule: **every card has a visual, and every visual moves.** Each one is small (a 240 px tall `.vis` box on top of the card), loops forever while visible, and shows the feature doing its job, not decoration. All of these are in `examples/content-hub/index.v2.html`; search for the id.

Write each as a scene (`assets/snippets/scene.js`): an async function that plays one round and returns; the runner repeats it while the element is on screen and stops when it leaves.

| Visual | Shows | How | id in example |
|---|---|---|---|
| Week grid | "the plan is already made" | 5 day columns × 4 slots fill with platform colours one by one, then today's slots pulse in turn | `#semanita` |
| Slots | "each network has its time" | dashed squares with times; glossy icons drop in from above with a spring, one after another | `#slots` |
| Slide shuffle | "the visual comes with it" | 5 real output images stacked and fanned; every 1.5 s the top one goes to the back | `#miniCar` |
| Name typer | "it asks you 7 questions" | the product's welcome in miniature; names type into the field, pause, clear, next name | `#bienNom` |
| Calendar fill | "your week fills itself" | event chips drop into a 5-day grid row by row, then some flip to "Lista" | `#cal` |
| Change request | "ask for changes in your words" | a request types into the input, the sentence gets struck in red, then replaced by a shorter green one | `#cambio` |
| Memory chips | "it remembers your rules" | rule chips slide in one by one, staggered offsets | `#memo` |
| Streak | "every day counts" | flame bobbing, number counts up as weekday circles turn orange | `#rach` |
| Struck claim | "it never invents numbers" | two real-number rows with checks; a hype claim slides in, then gets struck and greys out | `#inventada` |
| Folder | "everything lives on your Mac" | file cards (POST, JPG, NOTA) fly in and drop into a folder, CSS keyframes only | `.carpeta` |
| Day / night | "light and dark" | the real light screenshot; the dark one reveals over it with a circular `clip-path` from the theme toggle's position, every 2.8 s | `#temaVis` |
| Program steps | "6 weeks, in order" | tiles highlight in turn while a progress bar fills, then reset | `#semanas` |

Bigger moves (see design-moves.md): the live mockup loop, the drag board, the hero sentence, the loader.

## Picking

1. Write the card's claim in 5 words.
2. Ask: what would I *see* if this were true? That is the visual.
3. Prefer the product's real UI pieces (its chips, its colours, its output) over abstract shapes.
4. Keep each loop 3 to 7 seconds, with a 1 to 2.5 s rest at the end state so it can be read.
5. Vary the motion type across a row: one drop, one type, one shuffle. Three identical fades in a row look templated.
