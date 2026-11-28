#!/usr/bin/env python3
"""Color-code overview buttons, enhance speed bar, and sharpen building/resource icon strips."""

import colorsys
import os
import pathlib
import subprocess
import tempfile
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HOI4_ROOT = pathlib.Path(
    os.environ.get(
        "HOI4_ROOT",
        "/home/gero/Games/Steam/steamapps/common/Hearts of Iron IV",
    )
)
PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
HOI4_IFACE_GFX = HOI4_ROOT / "gfx/interface"
MOD_IFACE_GFX = PROJECT_ROOT / "mod/gfx/interface"

OVERVIEW_BUTTONS: dict[str, tuple[tuple[int, int, int], float, float]] = {
    "topbar/armyoverview_button.dds": ((135, 195, 95), 0.82, 1.08),
    "topbar/navyoverview_button.dds": ((85, 155, 235), 0.86, 1.12),
    "topbar/airoverview_button.dds": ((80, 205, 235), 0.86, 1.10),
}


def tint_metallic(
    img: Image.Image,
    target_rgb: tuple[int, int, int],
    strength: float,
    bright: float,
    lum_floor: float = 0.10,
) -> Image.Image:
    """Apply luminance-preserving neutral-base metallic tint while preserving alpha."""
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
            mask = max(0.0, min(1.0, (lum - lum_floor) / 0.45)) * strength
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


def enhance_speed_step(img: Image.Image) -> Image.Image:
    """Make active (emerald) and paused (crimson-amber) speed bar frames pop cleanly."""
    rgba = img.convert("RGBA")
    w, h = rgba.size
    fw = w // 3
    f0 = ImageEnhance.Contrast(rgba.crop((0, 0, fw, h))).enhance(1.15)
    f1 = tint_metallic(rgba.crop((fw, 0, fw * 2, h)), (95, 225, 115), 0.90, 1.18, lum_floor=0.08)
    f2 = tint_metallic(rgba.crop((fw * 2, 0, w, h)), (235, 95, 75), 0.90, 1.22, lum_floor=0.08)

    out = Image.new("RGBA", (w, h))
    out.paste(f0, (0, 0))
    out.paste(f1, (fw, 0))
    out.paste(f2, (fw * 2, 0))
    return out


def crisp_strip(img: Image.Image) -> Image.Image:
    """Enhance vibrance, contrast, and crispness on icon strips while keeping exact alpha."""
    rgba = img.convert("RGBA")
    alpha = rgba.split()[3]
    arr = np.asarray(rgba.convert("RGB"), dtype=np.float32) / 255.0

    # Selective +22% vibrance
    max_c = np.max(arr, axis=2, keepdims=True)
    min_c = np.min(arr, axis=2, keepdims=True)
    sat = max_c - min_c
    mean_c = 0.299 * arr[..., 0:1] + 0.587 * arr[..., 1:2] + 0.114 * arr[..., 2:3]
    vib = 0.22 * (1.0 - np.clip(sat * 1.2, 0.0, 1.0))
    arr = np.clip(mean_c + (arr - mean_c) * (1.0 + vib), 0.0, 1.0)

    rgb = Image.fromarray((arr * 255.0 + 0.5).astype(np.uint8), mode="RGB")
    rgb = ImageEnhance.Contrast(rgb).enhance(1.12)
    rgb = rgb.filter(ImageFilter.UnsharpMask(radius=0.6, percent=55, threshold=2))
    return Image.merge("RGBA", (*rgb.split(), alpha))


def save_dds(img: Image.Image, dst: pathlib.Path, mipmaps: int, tmp: pathlib.Path, tag: str) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_png = tmp / f"{tag}.png"
    img.save(tmp_png)
    subprocess.run(
        [
            "magick",
            str(tmp_png),
            "-define",
            "dds:compression=none",
            "-define",
            f"dds:mipmaps={mipmaps}",
            str(dst),
        ],
        check=True,
    )


def main() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = pathlib.Path(td)

        for rel, (rgb, strength, bright) in OVERVIEW_BUTTONS.items():
            src = HOI4_IFACE_GFX / rel
            dst = MOD_IFACE_GFX / rel
            img = Image.open(src)
            save_dds(tint_metallic(img, rgb, strength, bright), dst, 0, tmp, dst.stem)
            print(f"OK {rel} ({img.size[0]}x{img.size[1]})")

        speed_rel = "topbar/speed_step.dds"
        speed_img = Image.open(HOI4_IFACE_GFX / speed_rel)
        save_dds(enhance_speed_step(speed_img), MOD_IFACE_GFX / speed_rel, 0, tmp, "speed_step")
        print(f"OK {speed_rel} ({speed_img.size[0]}x{speed_img.size[1]})")

        for strip_rel in ("buildings/building_icon_strip.dds", "resources_strip.dds"):
            src = HOI4_IFACE_GFX / strip_rel
            dst = MOD_IFACE_GFX / strip_rel
            img = Image.open(src)
            save_dds(crisp_strip(img), dst, 0, tmp, dst.stem)
            print(f"OK {strip_rel} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
