# HANDOFF — u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b

The Product Photo Prompt Formula. $2 free, paid top 10 ($0.63 down to
$0.02), closes 2026-12-15T06:05Z. Account @golden-walrus-30, free only.
Builder stops before bundle/submit; coordinator bundles after this run
completes (usage rows only exist then).

## Gate / brief (kit RULES.txt, read fully)

- `/output/entry.txt` UTF-8, 1–780 characters, not only whitespace.
- Brief: one reusable fill-in prompt formula + one filled example on a
  specific small product, under 120 words; slots for lighting,
  background, camera angle, lens and style.
- Judge pairwise, in order: (1) is such a formula, (2) every photographic
  decision locked as a slot, (3) reusable with one/two word swaps,
  (4) filled example resolves into a shootable scene, (5) plain/compact
  enough to paste into an image tool today.
- RULES matches the task brief; no contradiction. Kit `init` is for
  source-bundle entries only (refuses a repo with a commit/LICENSE,
  creates a bundle anchor), so for this GitHub entry: MIT LICENSE +
  `.makefun/owner.json` naming the prize wallet, per RULES "Before you
  submit" step 1.

## Strategy / target

Target: top-10 paid. Win criteria 2+3 outright: every slot carries a
concrete locked default (softbox position, fill card, 85mm f/8,
45-degree three-quarter, seamless sweep, square 1:1, 80% frame fill) so
nothing is left to guess, and reusability is stated as an instruction
("Swap only PRODUCT and sweep color; keep the rest"). Example mirrors
the template slot-for-slot on a specific product (matte sage speckled
ceramic mug) so it reads as a scene that could actually be shot.
Negative slot covers the classic AI product-photo failures (props,
text, hands, blur, warped label, glare).

## Candidates (each ≤780 chars, ≤120 words)

### A — 709 chars, 97 words (draft; winner after revision, 749/100)

Template: Studio e-commerce photo of [PRODUCT: name, material, color, key detail], centered, filling 80% of frame, on [BACKGROUND: seamless matte sweep, color], lit by [LIGHTING: large softbox upper-left + white fill card right, soft shadow beneath], shot [ANGLE: 45-degree three-quarter, slightly above], [LENS: 85mm, f/8, sharp edge-to-edge], [STYLE: minimal premium catalog, true color, clean negative space]. Negative: [no props, text, hands, blur, warped label, harsh glare].
Example: matte sage speckled ceramic mug; seamless warm-white sweep; softbox upper-left + fill card right; 45-degree three-quarter, slightly above; 85mm f/8; minimal premium catalog; negative: no props, text, hands, blur, glare.

Revision to winner: added "square 1:1" to STYLE, added the explicit
swap instruction, compacted the negative lists. Final: 749 chars,
100 words.

### B — 573 chars, 82 words

Template: Beautiful product photo of [PRODUCT] in a cozy [SETTING: kitchen counter / desk / bathroom shelf] with [PROPS: plant, linen, coffee beans], warm [LIGHTING: golden window light], [BACKGROUND: blurred lifestyle scene], shot from [ANGLE: front], [LENS: 50mm, f/2.8, dreamy bokeh], [STYLE: Instagram lifestyle]. Negative: [dark, messy, low quality].
Example: amber glass candle jar on a wooden desk with eucalyptus, linen cloth and coffee beans, golden window light, blurred bookshelf behind, front view, 50mm f/2.8 bokeh, cozy Instagram style; negative: dark, messy.

### C — 373 chars, 48 words

Template: Professional photo of [PRODUCT] on [BACKGROUND], [LIGHTING: bright studio light], [ANGLE: front view], [LENS: sharp focus], [STYLE: clean e-commerce]. Negative: [blurry, distorted, extra items].
Example: blue wireless earbuds case on white background, bright studio light, front view, sharp focus, clean e-commerce style; negative: blurry, distorted, extra items.

## Pairwise mock-judge verdicts

- A vs B: A wins. B is a lifestyle scene, not a studio catalog shot:
  props/setting slots must be rewritten per product (fails criterion 3),
  f/2.8 bokeh leaves most of the product soft, and "golden window
  light" is not a locked studio decision (criterion 2). A locks every
  decision and swaps in one line.
- A vs C: A wins clearly. C names the slots but locks nothing
  ("bright studio light", "sharp focus", bare [BACKGROUND]) — the
  filler is left guessing on every decision (criterion 2), and its
  example adds no shootable detail (criterion 4).
- B vs C: B wins on specificity (real lens, aperture, scene) despite
  weaker reusability; C is generic filler.

Winner: A revised (749 chars, 100 words). Mock-judge answer: yes,
prize-zone plausible — it is the only candidate that is simultaneously
fully locked, one-swap reusable, and paste-ready.

## Files

- `main.py` — stdlib only; writes winner to `entry.txt` in
  `MAKEFUN_OUTPUT_DIR` or `/output`; asserts gate + word cap; read-back.
- `README.md` — 3 live badges + About + entry text.
- `prompt-micro.txt` — user's verbatim order.
- `LICENSE` — MIT. `.makefun/owner.json` — prize wallet claim file.
- `HANDOFF.md` — this file (committed without commit hash).

## Verification

- Normal run and `python3 -S -P -s` run into separate temp dirs,
  byte-identical outputs (`cmp`), counts inside gate. See builder
  report for exact numbers.
- Repo: Angga-Nugraha/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b
  (fresh, public). Commit hash reported by builder, not recorded here.
