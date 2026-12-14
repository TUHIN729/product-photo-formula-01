#!/usr/bin/env python3
"""Write one reusable product-photo prompt formula to /output/entry.txt."""
import os

ENTRY = (
    "FORMULA (swap brackets): Studio e-commerce photo of "
    "[product: material+colour], centred on [surface: pale stone], "
    "against [background: seamless warm-white], "
    "[lighting: diffused softbox upper-left, bounce right, soft shadow], "
    "[angle: 45-degree three-quarter, eye-level], "
    "[lens: 85mm, f/8, tack-sharp], "
    "[crop: square, fills 70%, space above], "
    "[style: minimal premium], true colour, "
    "no hands/text/props/watermark/distortion.\n"
    "EXAMPLE: Studio e-commerce photo of amber-glass serum bottle, black "
    "dropper cap, centred on pale stone, against seamless warm-white, "
    "diffused softbox upper-left, bounce right, soft shadow, 45-degree three-quarter "
    "eye-level, 85mm f/8 tack-sharp, square crop fills 70%, space above, "
    "minimal premium, true colour, no hands/text/props/watermark/distortion."
)


def main() -> None:
    output = os.environ.get("OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(os.path.abspath(output))
    os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
