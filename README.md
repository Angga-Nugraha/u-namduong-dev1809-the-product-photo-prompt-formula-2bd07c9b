# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Angga-Nugraha/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Angga-Nugraha/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

## About

A make.fun micro entry: one reusable fill-in AI image prompt formula that
turns any small product into a studio-quality e-commerce photo, plus one
filled example. Every photographic decision is locked as a slot —
lighting, background, camera angle, lens and style — with a negative
prompt slot, so a seller swaps only the product and sweep color and
pastes the rest into an image tool unchanged. `main.py` (stdlib only)
writes the entry to `entry.txt` in `MAKEFUN_OUTPUT_DIR` or `/output`,
asserting the gate (1–780 characters, not only whitespace) and the
brief's 120-word cap, then reads it back to verify.

## Entry

Template: Studio e-commerce photo of [PRODUCT: name, material, color, key detail], centered, filling 80% of frame, on [BACKGROUND: seamless matte sweep, color], lit by [LIGHTING: large softbox upper-left + white fill card right, soft shadow beneath], shot [ANGLE: 45-degree three-quarter, slightly above], [LENS: 85mm, f/8, sharp edge-to-edge], [STYLE: minimal premium catalog, square 1:1, true color]. Swap only PRODUCT and sweep color; keep the rest. Negative: [no props/text/hands, blur, warped label, glare].
Example: matte sage speckled ceramic mug; seamless warm-white sweep; softbox upper-left + fill card right; 45-degree three-quarter, slightly above; 85mm f/8; minimal premium catalog, square 1:1; negative: no props/text/hands/blur/glare.
