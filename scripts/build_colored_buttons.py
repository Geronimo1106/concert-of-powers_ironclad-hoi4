#!/usr/bin/env python3
"""Color-code the 11 HOI4 v1.20 topbar toolbar buttons cleanly while preserving metallic contrast."""

import colorsys
import os
import pathlib
import subprocess
import tempfile
from PIL import Image, ImageDraw

HOI4_ROOT = pathlib.Path(
    os.environ.get(
        "HOI4_ROOT",
        "/home/gero/Games/Steam/steamapps/common/Hearts of Iron IV",
    )
)
PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
HOI4_TOOLBAR = HOI4_ROOT / "gfx/interface/topbar/toolbar"
MOD_TOOLBAR = PROJECT_ROOT / "mod/gfx/interface/topbar/toolbar"
PREVIEW_PATH = PROJECT_ROOT / "assets/buttons_preview.png"

# filename -> (target RGB tint, tint_strength, brightness_mult)
BUTTON_TINTS: dict[str, tuple[tuple[int, int, int], float, float]] = {
    "topbar_decisionview_button.dds": ((235, 185, 65), 0.78, 1.08),
    "intelligence_button.dds": ((175, 110, 245), 0.88, 1.12),
    "science_button.dds": ((70, 210, 240), 0.88, 1.10),
    "diplomacy_button.dds": ((85, 155, 245), 0.88, 1.12),
    "trade_button.dds": ((80, 210, 120), 0.85, 1.06),
    "international_market_button.dds": ((225, 130, 75), 0.82, 1.08),
    "construction_button.dds": ((245, 150, 50), 0.82, 1.08),
    "production_button.dds": ((95, 175, 225), 0.88, 1.12),
    "deployment_button.dds": ((140, 200, 85), 0.84, 1.06),
    "ledger_button.dds": ((230, 85, 95), 0.88, 1.12),
    "staff_office_button.dds": ((215, 195, 95), 0.75, 1.06),
}


def tint_button(img: Image.Image, target_rgb: tuple[int, int, int], strength: float, bright: float) -> Image.Image:
    """Apply luminance-preserving metallic color tint to a 2-frame toolbar button."""
    rgba = img.convert("RGBA")
    px = rgba.load()
    w, h = rgba.size
    tr, tg, tb = [c / 255.0 for c in target_rgb]
    th, ts, _ = colorsys.rgb_to_hsv(tr, tg, tb)

    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            rf, gf, bf = r / 255.0, g / 255.0, b / 255.0
            lum = 0.299 * rf + 0.587 * gf + 0.114 * bf
            # Keep dark borders neutral, tint mid/high metallic tones cleanly
            mask = max(0.0, min(1.0, (lum - 0.10) / 0.45)) * strength
            tinted_r, tinted_g, tinted_b = colorsys.hsv_to_rgb(
                th, ts, min(1.0, lum * bright)
            )
            nr = lum * (1.0 - mask) + tinted_r * mask
            ng = lum * (1.0 - mask) + tinted_g * mask
            nb = lum * (1.0 - mask) + tinted_b * mask
            px[x, y] = (
                max(0, min(255, int(round(nr * 255)))),
                max(0, min(255, int(round(ng * 255)))),
                max(0, min(255, int(round(nb * 255)))),
                a,
            )
    return rgba


def main() -> None:
    MOD_TOOLBAR.mkdir(parents=True, exist_ok=True)
    PREVIEW_PATH.parent.mkdir(parents=True, exist_ok=True)

    preview_rows: list[tuple[str, Image.Image]] = []
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = pathlib.Path(tmpdir)
        for name, (rgb, strength, bright) in BUTTON_TINTS.items():
            src = HOI4_TOOLBAR / name
            dst = MOD_TOOLBAR / name
            tmp_in = tmp / f"{name}.in.png"
            tmp_out = tmp / f"{name}.out.png"

            subprocess.run(["magick", str(src), str(tmp_in)], check=True)
            img = Image.open(tmp_in)
            tinted = tint_button(img, rgb, strength, bright)
            tinted.save(tmp_out)

            subprocess.run(
                [
                    "magick",
                    str(tmp_out),
                    "-define",
                    "dds:compression=none",
                    "-define",
                    "dds:mipmaps=0",
                    str(dst),
                ],
                check=True,
            )
            preview_rows.append((name, tinted.copy()))
            print(f"OK {name}")

    # Build contact sheet for visual verification
    sheet_w = 420
    row_h = 49
    sheet = Image.new("RGBA", (sheet_w, row_h * len(preview_rows) + 12), (24, 28, 32, 255))
    draw = ImageDraw.Draw(sheet)
    for idx, (name, btn) in enumerate(preview_rows):
        y = 6 + idx * row_h
        sheet.alpha_composite(btn, (10, y))
        draw.text((132, y + 14), name, fill=(230, 235, 240, 255))
    sheet.save(PREVIEW_PATH)
    print(f"Preview written to {PREVIEW_PATH}")


if __name__ == "__main__":
    main()
