"""Render a 1080x1080 LinkedIn hero image from an HTML template via Playwright.

Usage:
    uv run python scripts/render_hero.py <input.html> <output.png>

The input HTML must contain an element with class="canvas" sized to exactly
1080x1080 CSS pixels. The element is screenshotted at device_scale_factor=2,
producing a 2160x2160 PNG.
"""

import struct
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

CANVAS_SELECTOR = ".canvas"
VIEWPORT_SIZE = 1080
DEVICE_SCALE_FACTOR = 2
EXPECTED_PNG_SIZE = VIEWPORT_SIZE * DEVICE_SCALE_FACTOR


def png_dimensions(png_path: Path) -> tuple[int, int]:
    with open(png_path, "rb") as f:
        header = f.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{png_path} is not a valid PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def render(input_html: Path, output_png: Path) -> None:
    if not input_html.exists():
        raise FileNotFoundError(f"Input HTML not found: {input_html}")

    output_png.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            page = browser.new_page(
                viewport={"width": VIEWPORT_SIZE, "height": VIEWPORT_SIZE},
                device_scale_factor=DEVICE_SCALE_FACTOR,
            )
            page.goto(input_html.resolve().as_uri())

            canvas = page.locator(CANVAS_SELECTOR)
            if canvas.count() == 0:
                raise RuntimeError(
                    f"No element matching '{CANVAS_SELECTOR}' found in {input_html}"
                )

            canvas.first.screenshot(path=str(output_png))
        finally:
            browser.close()

    width, height = png_dimensions(output_png)
    if (width, height) != (EXPECTED_PNG_SIZE, EXPECTED_PNG_SIZE):
        raise ValueError(
            f"Output PNG is {width}x{height}, expected "
            f"{EXPECTED_PNG_SIZE}x{EXPECTED_PNG_SIZE}. "
            f"Check that '{CANVAS_SELECTOR}' is exactly "
            f"{VIEWPORT_SIZE}x{VIEWPORT_SIZE} CSS px in {input_html}."
        )


def main() -> int:
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <input.html> <output.png>", file=sys.stderr)
        return 1

    input_html = Path(sys.argv[1])
    output_png = Path(sys.argv[2])

    try:
        render(input_html, output_png)
    except Exception as exc:
        print(f"render_hero.py: error: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote {output_png} ({EXPECTED_PNG_SIZE}x{EXPECTED_PNG_SIZE})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
