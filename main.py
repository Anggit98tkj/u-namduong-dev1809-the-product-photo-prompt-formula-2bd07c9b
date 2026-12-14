import os
from pathlib import Path

ENTRY = (
    "Template: Studio e-commerce photo, [PRODUCT, material/color] centered on "
    "[SURFACE], seamless [BACKGROUND] backdrop, filling 80% of frame; camera angle "
    "[45° three-quarter at product height]; lens [85mm, f/8, sharp front-to-back]; "
    "lighting [large softbox upper-left, white fill right, rim light behind]; "
    "style [clean minimal, true colors, crisp label/details, soft shadow, square "
    "crop, ultra-sharp; no hands, props, text, glare]. Swap only brackets.\n\n"
    "Example: Matte sage ceramic mug centered on pale oak, seamless warm-white "
    "backdrop, 80% of frame; 45° three-quarter at mug height; 85mm f/8, sharp "
    "front-to-back; softbox upper-left, white fill right, rim light behind; "
    "clean minimal, true colors, crisp glaze, soft shadow, square crop, "
    "ultra-sharp; no hands, props, text, glare."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
