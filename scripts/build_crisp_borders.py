#!/usr/bin/env python3
"""Generate all 18 crisp, high-contrast border .dds textures from HOI4 v1.20 vanilla files."""

import os
import pathlib
import subprocess
import tempfile
from PIL import Image, ImageEnhance, ImageFilter

HOI4_ROOT = pathlib.Path(
    os.environ.get(
        "HOI4_ROOT",
        "/home/gero/Games/Steam/steamapps/common/Hearts of Iron IV",
    )
)
PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
HOI4_TERRAIN = HOI4_ROOT / "map/terrain"
MOD_TERRAIN = PROJECT_ROOT / "mod/map/terrain"

# (filename, compression, mipmaps_flag, alpha_boost, contrast_boost, optional_rgb_tint)
SPECS: list[tuple[str, str, str, float, float, tuple[int, int, int] | None]] = [
    ("border_country_0.dds", "none", "8", 1.18, 1.20, None),
    ("border_country_1.dds", "none", "0", 1.18, 1.20, None),
    ("border_country_2.dds", "none", "0", 1.18, 1.20, None),
    ("border_province_0.dds", "dxt5", "6", 1.12, 1.15, None),
    ("border_province_1.dds", "none", "0", 1.12, 1.15, None),
    ("border_province_2.dds", "none", "0", 1.12, 1.15, None),
    ("border_state_0.dds", "dxt5", "7", 1.16, 1.18, None),
    ("border_state_1.dds", "none", "0", 1.16, 1.18, None),
    ("border_state_2.dds", "none", "0", 1.16, 1.18, None),
    ("border_impassable_0.dds", "none", "7", 1.22, 1.20, (220, 48, 42)),
    ("border_impassable_1.dds", "none", "6", 1.22, 1.20, (220, 48, 42)),
    ("border_impassable_2.dds", "none", "5", 1.22, 1.20, (220, 48, 42)),
    ("border_sea_0.dds", "none", "6", 1.15, 1.18, None),
    ("border_sea_1.dds", "none", "0", 1.15, 1.18, None),
    ("border_sea_2.dds", "none", "0", 1.15, 1.18, None),
    ("border_sea_region_0.dds", "dxt5", "6", 1.18, 1.20, None),
    ("border_sea_region_1.dds", "none", "0", 1.18, 1.20, None),
    ("border_sea_region_2.dds", "none", "0", 1.18, 1.20, None),
]


def apply_tint(rgb: Image.Image, tint: tuple[int, int, int]) -> Image.Image:
    """Blend crisp crimson tint onto border RGB while preserving shading."""
    out = rgb.copy()
    px = out.load()
    w, h = out.size
    tr, tg, tb = tint
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
            scale = 0.45 + 0.65 * lum
            nr = min(255, int(round(r * 0.25 + tr * scale * 0.75)))
            ng = min(255, int(round(g * 0.25 + tg * scale * 0.75)))
            nb = min(255, int(round(b * 0.25 + tb * scale * 0.75)))
            px[x, y] = (nr, ng, nb)
    return out


def process_border(
    src: pathlib.Path,
    dst: pathlib.Path,
    compression: str,
    mipmaps: str,
    alpha_boost: float,
    contrast_boost: float,
    tint: tuple[int, int, int] | None,
) -> None:
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_in = pathlib.Path(tmpdir) / "in.png"
        tmp_out = pathlib.Path(tmpdir) / "out.png"
        subprocess.run(["magick", str(src), str(tmp_in)], check=True)

        img = Image.open(tmp_in).convert("RGBA")
        r, g, b, a = img.split()

        rgb = Image.merge("RGB", (r, g, b))
        rgb = rgb.filter(ImageFilter.UnsharpMask(radius=0.8, percent=90, threshold=2))
        rgb = ImageEnhance.Contrast(rgb).enhance(contrast_boost)
        if tint is not None:
            rgb = apply_tint(rgb, tint)

        a = a.point(lambda v: min(255, int(round(v * alpha_boost))))

        out = Image.merge("RGBA", (*rgb.split(), a))
        out.save(tmp_out)

        subprocess.run(
            [
                "magick",
                str(tmp_out),
                "-define",
                f"dds:compression={compression}",
                "-define",
                f"dds:mipmaps={mipmaps}",
                str(dst),
            ],
            check=True,
        )


def main() -> None:
    MOD_TERRAIN.mkdir(parents=True, exist_ok=True)
    for name, comp, mips, a_boost, c_boost, tint in SPECS:
        src = HOI4_TERRAIN / name
        dst = MOD_TERRAIN / name
        process_border(src, dst, comp, mips, a_boost, c_boost, tint)
        info = subprocess.check_output(["magick", "identify", str(dst)], text=True).strip()
        print(f"OK {name}: {info}")


if __name__ == "__main__":
    main()
