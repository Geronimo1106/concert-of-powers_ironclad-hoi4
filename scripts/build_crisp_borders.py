#!/usr/bin/env python3
"""Generate crisp, high-contrast border .dds textures from HOI4 v1.20 vanilla files."""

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

# (filename, compression, mipmaps_flag, alpha_boost, contrast_boost)
SPECS = [
    ("border_country_0.dds", "none", "8", 1.18, 1.20),
    ("border_country_1.dds", "none", "0", 1.18, 1.20),
    ("border_country_2.dds", "none", "0", 1.18, 1.20),
    ("border_province_0.dds", "dxt5", "6", 1.12, 1.15),
    ("border_province_1.dds", "none", "0", 1.12, 1.15),
    ("border_province_2.dds", "none", "0", 1.12, 1.15),
]


def process_border(
    src: pathlib.Path,
    dst: pathlib.Path,
    compression: str,
    mipmaps: str,
    alpha_boost: float,
    contrast_boost: float,
) -> None:
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_in = pathlib.Path(tmpdir) / "in.png"
        tmp_out = pathlib.Path(tmpdir) / "out.png"
        subprocess.run(["magick", str(src), str(tmp_in)], check=True)

        img = Image.open(tmp_in).convert("RGBA")
        r, g, b, a = img.split()

        # Subtle crispness on RGB and stronger contrast/alpha on border stroke
        rgb = Image.merge("RGB", (r, g, b))
        rgb = rgb.filter(ImageFilter.UnsharpMask(radius=0.8, percent=90, threshold=2))
        rgb = ImageEnhance.Contrast(rgb).enhance(contrast_boost)

        # Boost alpha slightly so borders remain sharp without harsh clipping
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
    for name, comp, mips, a_boost, c_boost in SPECS:
        src = HOI4_TERRAIN / name
        dst = MOD_TERRAIN / name
        process_border(src, dst, comp, mips, a_boost, c_boost)
        info = subprocess.check_output(
            ["magick", "identify", str(dst)], text=True
        ).strip()
        print(f"OK {name}: {info}")


if __name__ == "__main__":
    main()
