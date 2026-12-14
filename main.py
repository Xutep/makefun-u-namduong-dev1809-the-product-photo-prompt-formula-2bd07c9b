"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

FORMULA = (
    "FORMULA (swap only [PRODUCT]):\n"
    "Studio e-commerce photo of [PRODUCT], centered, 70% of frame. "
    "Lighting: [large softbox 45 degrees camera-left, white bounce card "
    "right, soft shadow beneath]. Background: [seamless matte warm-white "
    "sweep]. Angle: [eye-level, straight-on, turned 15 degrees]. Lens: "
    "[85mm, f/8, ISO 100, sharp front to back]. Style: [photorealistic, clean premium "
    "catalog, true color, crisp label, square crop, no props, people, text].\n"
    "EXAMPLE: Studio photo of a matte sage ceramic mug, centered, 70% of "
    "frame, large softbox 45 degrees camera-left, bounce card right, soft "
    "shadow beneath, seamless matte warm-white sweep, eye-level, turned 15 "
    "degrees, 85mm f/8 ISO 100, sharp throughout, clean premium catalog, "
    "true color, square crop, no props, people, text.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(FORMULA)


if __name__ == "__main__":
    main()
