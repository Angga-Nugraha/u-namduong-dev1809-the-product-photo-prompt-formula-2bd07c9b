"""The Product Photo Prompt Formula - make.fun micro entry.

Writes one reusable fill-in AI image prompt formula plus one filled
example to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
Stdlib only, so it runs in the grader image unchanged.
"""

import os

ENTRY = """Template: Studio e-commerce photo of [PRODUCT: name, material, color, key detail], centered, filling 80% of frame, on [BACKGROUND: seamless matte sweep, color], lit by [LIGHTING: large softbox upper-left + white fill card right, soft shadow beneath], shot [ANGLE: 45-degree three-quarter, slightly above], [LENS: 85mm, f/8, sharp edge-to-edge], [STYLE: minimal premium catalog, square 1:1, true color]. Swap only PRODUCT and sweep color; keep the rest. Negative: [no props/text/hands, blur, warped label, glare].
Example: matte sage speckled ceramic mug; seamless warm-white sweep; softbox upper-left + fill card right; 45-degree three-quarter, slightly above; 85mm f/8; minimal premium catalog, square 1:1; negative: no props/text/hands/blur/glare."""


REQUIRED_SLOTS = ("[PRODUCT:", "[BACKGROUND:", "[LIGHTING:", "[ANGLE:",
                  "[LENS:", "[STYLE:", "Negative:", "Example:")


def validate(entry):
    # Gate: UTF-8 text, 1-780 characters, not only whitespace.
    # Brief: under 120 words in all, every photographic decision a slot.
    assert entry.strip(), "entry must not be only whitespace"
    assert 1 <= len(entry) <= 780, f"entry is {len(entry)} chars, gate is 1-780"
    assert len(entry.split()) <= 120, f"entry is {len(entry.split())} words, brief caps at 120"
    entry.encode("utf-8")  # must be encodable as UTF-8
    for slot in REQUIRED_SLOTS:
        assert slot in entry, f"missing slot {slot}"


def main():
    validate(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    with open(path, encoding="utf-8") as fh:
        read_back = fh.read()
    assert read_back == ENTRY, "read-back differs from entry text"
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
