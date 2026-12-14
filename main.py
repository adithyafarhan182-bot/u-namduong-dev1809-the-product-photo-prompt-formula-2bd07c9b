"""Write one reusable product-photo prompt formula to /output/entry.txt."""

import os

SWAP_LINE = "SWAP ONLY: [COLOR], [PRODUCT], [BACKDROP]."

TEMPLATE = (
    "TEMPLATE: Studio e-commerce photo of [COLOR] [PRODUCT], centered, "
    "fills 80% frame; LIGHTING: soft diffused key left, fill right, "
    "subtle rim; BACKGROUND: seamless [BACKDROP] backdrop, soft shadow; "
    "ANGLE: eye-level three-quarter; LENS: 85mm f/8, sharp throughout; "
    "STYLE: photorealistic minimalist, true color, crisp detail, "
    "no people/props/text, square crop."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of sage ceramic mug, centered, "
    "fills 80% frame; LIGHTING: soft diffused key left, fill right, "
    "subtle rim; BACKGROUND: seamless warm-white backdrop, soft shadow; "
    "ANGLE: eye-level three-quarter; LENS: 85mm f/8, sharp throughout; "
    "STYLE: photorealistic minimalist, true color, crisp detail, "
    "no people/props/text, square crop."
)

ENTRY = SWAP_LINE + "\n" + TEMPLATE + "\n" + EXAMPLE + "\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
