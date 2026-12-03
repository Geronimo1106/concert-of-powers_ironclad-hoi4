#!/usr/bin/env python3
"""Remaster HOI4 v1.20 major leader portraits (with optional custom PNG/JPG overrides)."""

import argparse
import pathlib
import subprocess
import tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from _paths import PROJECT_ROOT, find_hoi4_root

HOI4_ROOT = find_hoi4_root()
RAW_DIR = PROJECT_ROOT / "assets/portraits_raw"
MOD_ROOT = PROJECT_ROOT / "mod"
PREVIEW_PATH = PROJECT_ROOT / "assets/portraits_preview.png"
THUMBNAIL_PATH = MOD_ROOT / "thumbnail.png"

TARGET_W, TARGET_H = 156, 210

# (key, vanilla_rel_path, [mod_rel_paths])
PORTRAITS: list[tuple[str, str, list[str]]] = [
    (
        "ITA_benito_mussolini",
        "gfx/leaders/ITA/Portrait_Italy_Benito_Mussolini.dds",
        ["gfx/leaders/ITA/Portrait_Italy_Benito_Mussolini.dds"],
    ),
    (
        "ITA_emperor_mussolini",
        "integrated_dlc/dlc022_waking_the_tiger/gfx/leaders/ITA/emperor_mussolini.dds",
        ["gfx/leaders/ITA/emperor_mussolini.dds"],
    ),
    (
        "ITA_vittorio_emanuele_iii",
        "gfx/leaders/ITA/portrait_ITA_vittorio_emanuele_III.dds",
        ["gfx/leaders/ITA/portrait_ITA_vittorio_emanuele_III.dds"],
    ),
    (
        "ENG_stanley_baldwin",
        "gfx/leaders/ENG/Portrait_Britain_Stanley_Baldwin.dds",
        ["gfx/leaders/ENG/Portrait_Britain_Stanley_Baldwin.dds"],
    ),
    (
        "ENG_neville_chamberlain",
        "gfx/leaders/ENG/Portrait_Britain_Neville_Chamberlain.dds",
        ["gfx/leaders/ENG/Portrait_Britain_Neville_Chamberlain.dds"],
    ),
    (
        "ENG_winston_churchill",
        "gfx/leaders/ENG/Portrait_Britain_Winston_Churchill.dds",
        ["gfx/leaders/ENG/Portrait_Britain_Winston_Churchill.dds"],
    ),
    (
        "FRA_pierre_laval",
        "gfx/leaders/FRA/portrait_fra_pierre_laval.dds",
        ["gfx/leaders/FRA/portrait_fra_pierre_laval.dds"],
    ),
    (
        "FRA_edouard_daladier",
        "gfx/leaders/FRA/Portrait_France_Edouard_Daladier.dds",
        ["gfx/leaders/FRA/Portrait_France_Edouard_Daladier.dds"],
    ),
    (
        "USA_franklin_roosevelt",
        "gfx/leaders/USA/Portrait_USA_Franklin_Roosevelt.dds",
        ["gfx/leaders/USA/Portrait_USA_Franklin_Roosevelt.dds"],
    ),
    (
        "SOV_joseph_stalin",
        "gfx/leaders/SOV/Portrait_Soviet_Joseph_Stalin.dds",
        ["gfx/leaders/SOV/Portrait_Soviet_Joseph_Stalin.dds"],
    ),
    (
        "GER_konrad_adenauer",
        "gfx/leaders/GER/Portrait_Germany_Konrad_Adenauer.dds",
        ["gfx/leaders/GER/Portrait_Germany_Konrad_Adenauer.dds"],
    ),
    (
        "GER_wilhelm_ii",
        "integrated_dlc/dlc022_waking_the_tiger/gfx/leaders/GER/portrait_ger_wilhelm_ii.dds",
        ["gfx/leaders/GER/portrait_ger_wilhelm_ii.dds"],
    ),
    (
        "GER_wilhelm_iii",
        "integrated_dlc/dlc022_waking_the_tiger/gfx/leaders/GER/portrait_ger_wilhelm_iii.dds",
        ["gfx/leaders/GER/portrait_ger_wilhelm_iii.dds"],
    ),
    (
        "GER_wilhelm_iv",
        "gfx/leaders/GER/portrait_GER_wilhelm_iv.dds",
        ["gfx/leaders/GER/portrait_GER_wilhelm_iv.dds"],
    ),
    (
        "GER_victoria",
        "integrated_dlc/dlc022_waking_the_tiger/gfx/leaders/GER/portrait_ger_victoria_louise.dds",
        ["gfx/leaders/GER/portrait_ger_victoria_louise.dds"],
    ),
    (
        "GER_august_von_mackensen",
        "integrated_dlc/dlc022_waking_the_tiger/gfx/leaders/GER/portrait_ger_august_von_mackensen.dds",
        ["gfx/leaders/GER/portrait_ger_august_von_mackensen.dds"],
    ),
    (
        "ALB_king_zog",
        "gfx/leaders/ALB/Portrait_Albania_King_Zog.dds",
        ["gfx/leaders/ALB/Portrait_Albania_King_Zog.dds"],
    ),
]


def load_vanilla_dds(dds_path: pathlib.Path, tmpdir: pathlib.Path, key: str) -> Image.Image:
    return Image.open(dds_path).convert("RGBA")


def find_custom_override(key: str) -> pathlib.Path | None:
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        candidate = RAW_DIR / f"{key}{ext}"
        if candidate.is_file():
            return candidate
    return None


def smart_crop_156x210(img: Image.Image) -> Image.Image:
    """Crop image to 156:210 ratio with top bias so heads/caps are preserved."""
    w, h = img.size
    target_ratio = TARGET_W / TARGET_H
    cur_ratio = w / h
    if abs(cur_ratio - target_ratio) > 0.005:
        if cur_ratio > target_ratio:
            new_w = int(round(h * target_ratio))
            x0 = (w - new_w) // 2
            img = img.crop((x0, 0, x0 + new_w, h))
        else:
            new_h = int(round(w / target_ratio))
            # Top-biased crop (22% from top slack) to avoid clipping hair/hats
            y0 = int(round((h - new_h) * 0.22))
            img = img.crop((0, y0, w, y0 + new_h))
    return img.resize((TARGET_W, TARGET_H), Image.Resampling.LANCZOS)


def bilateral_smooth_rgb(arr: np.ndarray, sigma_r: float = 0.055) -> np.ndarray:
    """Fast vectorized 3x3 edge-preserving filter to clean 16-bit DDS banding."""
    padded = np.pad(arr, ((1, 1), (1, 1), (0, 0)), mode="edge")
    acc = np.zeros_like(arr)
    wsum = np.zeros(arr.shape[:2] + (1,), dtype=np.float32)
    inv_2sr2 = 1.0 / (2.0 * sigma_r * sigma_r)
    h, w, _ = arr.shape
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            spatial_w = 1.0 if (dx == 0 and dy == 0) else (0.75 if (dx == 0 or dy == 0) else 0.5)
            nbr = padded[1 + dy : 1 + dy + h, 1 + dx : 1 + dx + w]
            diff = np.mean((nbr - arr) ** 2, axis=2, keepdims=True)
            weight = spatial_w * np.exp(-diff * inv_2sr2)
            acc += nbr * weight
            wsum += weight
    return acc / np.maximum(wsum, 1e-6)


def remaster_portrait(img: Image.Image) -> Image.Image:
    """Apply modern HOI4 DLC-style grading, de-banding, studio key light, and vignette."""
    rgba = smart_crop_156x210(img.convert("RGBA"))
    alpha = rgba.split()[3]

    # 2x upscale for clean sub-pixel de-banding and grading
    up = rgba.convert("RGB").resize((TARGET_W * 2, TARGET_H * 2), Image.Resampling.LANCZOS)
    arr = np.asarray(up, dtype=np.float32) / 255.0

    # 1) Subtle edge-preserving de-banding (cleans vanilla 16-bit RGB565 banding)
    arr = bilateral_smooth_rgb(arr, sigma_r=0.055)

    # 2) Gentle S-curve contrast without crushing deep shadows or blowing highlights
    s_curve = arr * arr * (3.0 - 2.0 * arr)
    arr = np.clip(arr * 0.78 + s_curve * 0.22, 0.0, 1.0)

    # 3) Selective vibrance (+14% on muted tones, tapered on already-saturated reds)
    max_c = np.max(arr, axis=2, keepdims=True)
    min_c = np.min(arr, axis=2, keepdims=True)
    sat = max_c - min_c
    mean_c = 0.299 * arr[..., 0:1] + 0.587 * arr[..., 1:2] + 0.114 * arr[..., 2:3]
    vibrance_amt = 0.14 * (1.0 - np.clip(sat * 1.4, 0.0, 1.0))
    arr = np.clip(mean_c + (arr - mean_c) * (1.0 + vibrance_amt), 0.0, 1.0)

    # 4) Subtle upper-left warm studio key light & soft dark bottom/edge vignette
    h2, w2, _ = arr.shape
    yy, xx = np.mgrid[0:h2, 0:w2].astype(np.float32)
    nx = (xx / (w2 - 1)) * 2.0 - 1.0
    ny = (yy / (h2 - 1)) * 2.0 - 1.0

    # Upper-left key light centered around (-0.55, -0.55)
    key_dist = np.sqrt((nx + 0.55) ** 2 + (ny + 0.55) ** 2)
    key = np.clip(1.0 - key_dist / 1.45, 0.0, 1.0) ** 1.6
    key_tint = np.array([1.03, 1.01, 0.98], dtype=np.float32)
    arr = np.clip(arr * (1.0 + 0.045 * key[..., None] * key_tint), 0.0, 1.0)

    # Soft studio vignette (stronger at bottom edge like modern DLC portraits)
    rad = np.sqrt((nx * 0.85) ** 2 + (ny * 0.78) ** 2)
    vig = 1.0 - 0.14 * np.clip((rad - 0.52) / 0.75, 0.0, 1.0) ** 1.5
    bottom_fade = 1.0 - 0.12 * np.clip((ny - 0.58) / 0.42, 0.0, 1.0) ** 1.4
    arr = np.clip(arr * (vig * bottom_fade)[..., None], 0.0, 1.0)

    out_rgb = Image.fromarray((arr * 255.0 + 0.5).astype(np.uint8), mode="RGB")
    out_rgb = out_rgb.resize((TARGET_W, TARGET_H), Image.Resampling.LANCZOS)
    out_rgb = out_rgb.filter(ImageFilter.UnsharpMask(radius=0.7, percent=65, threshold=2))

    return Image.merge("RGBA", (*out_rgb.split(), alpha))


def finish_custom_portrait(img: Image.Image) -> Image.Image:
    """Finish high-res Hirohito-style custom portrait cleanly without darkening bright backdrop."""
    rgba = smart_crop_156x210(img.convert("RGBA"))
    alpha = rgba.split()[3]
    arr = np.asarray(rgba.convert("RGB"), dtype=np.float32) / 255.0

    # Gentle bottom-12% fade matching Paradox portrait framing
    yy = np.linspace(-1.0, 1.0, TARGET_H, dtype=np.float32)[:, None]
    bottom_fade = 1.0 - 0.08 * np.clip((yy - 0.76) / 0.24, 0.0, 1.0) ** 1.4
    arr = np.clip(arr * bottom_fade[..., None], 0.0, 1.0)

    out_rgb = Image.fromarray((arr * 255.0 + 0.5).astype(np.uint8), mode="RGB")
    out_rgb = out_rgb.filter(ImageFilter.UnsharpMask(radius=0.6, percent=50, threshold=2))
    return Image.merge("RGBA", (*out_rgb.split(), alpha))


def save_dds_uncompressed(img: Image.Image, dst: pathlib.Path, tmpdir: pathlib.Path, tag: str) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_png = tmpdir / f"{tag}_out.png"
    img.save(tmp_png)
    subprocess.run(
        [
            "magick",
            str(tmp_png),
            "-define",
            "dds:compression=none",
            "-define",
            "dds:mipmaps=0",
            str(dst),
        ],
        check=True,
    )


def build_preview_sheet(pairs: list[tuple[str, Image.Image, Image.Image]]) -> None:
    cols = 3
    cell_w = TARGET_W * 2 + 28
    cell_h = TARGET_H + 34
    rows = (len(pairs) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * cell_w + 20, rows * cell_h + 20), (20, 24, 28, 255))
    draw = ImageDraw.Draw(sheet)

    for idx, (key, before, after) in enumerate(pairs):
        r, c = divmod(idx, cols)
        x0 = 14 + c * cell_w
        y0 = 12 + r * cell_h
        sheet.alpha_composite(before.resize((TARGET_W, TARGET_H)), (x0, y0))
        sheet.alpha_composite(after, (x0 + TARGET_W + 6, y0))
        draw.text((x0, y0 + TARGET_H + 6), f"{key} (Vanilla -> Remaster)", fill=(220, 225, 230, 255))

    PREVIEW_PATH.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(PREVIEW_PATH)


def build_thumbnail(portraits: dict[str, Image.Image]) -> None:
    size = 512
    thumb = Image.new("RGBA", (size, size), (20, 25, 29, 255))
    draw = ImageDraw.Draw(thumb)

    # Subtle diagonal studio background gradient
    for y in range(size):
        shade = int(20 + 14 * (1.0 - y / size))
        draw.line([(0, y), (size, y)], fill=(shade, shade + 5, shade + 8, 255))

    # Showcase 4 iconic portraits in middle band
    showcase_keys = [
        "ITA_benito_mussolini",
        "GER_victoria",
        "GER_wilhelm_ii",
        "ALB_king_zog",
    ]
    pw, ph = 104, 140
    gap = 12
    start_x = (size - (4 * pw + 3 * gap)) // 2
    y_strip = 175
    for i, key in enumerate(showcase_keys):
        p = portraits[key].resize((pw, ph), Image.Resampling.LANCZOS)
        px = start_x + i * (pw + gap)
        draw.rectangle([px - 2, y_strip - 2, px + pw + 1, y_strip + ph + 1], outline=(185, 150, 78, 255), width=2)
        thumb.alpha_composite(p, (px, y_strip))

    # Outer gold-brass border
    draw.rectangle([10, 10, size - 11, size - 11], outline=(185, 150, 78, 255), width=3)
    draw.rectangle([16, 16, size - 17, size - 17], outline=(95, 82, 52, 255), width=1)

    # Crisp typography
    try:
        font_lg = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans-Bold.ttf", 28)
        font_md = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans-Bold.ttf", 20)
        font_sm = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", 17)
    except OSError:
        font_lg = font_md = font_sm = ImageFont.load_default()

    draw.text((size // 2, 68), "KONZERT DER MÄCHTE", fill=(235, 198, 110, 255), font=font_lg, anchor="mm")
    draw.text((size // 2, 112), "IRONCLAD • IRONMAN EDITION", fill=(238, 240, 242, 255), font=font_md, anchor="mm")
    draw.text((size // 2, 378), "PORTRÄTS • KARTE • SHADER • UI", fill=(185, 195, 205, 255), font=font_sm, anchor="mm")
    draw.text((size // 2, 422), "100% ACHIEVEMENT KOMPATIBEL (v1.20.*)", fill=(120, 215, 145, 255), font=font_sm, anchor="mm")

    THUMBNAIL_PATH.parent.mkdir(parents=True, exist_ok=True)
    thumb.convert("RGB").save(THUMBNAIL_PATH)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build HOI4 leader DDS portraits and thumbnail.")
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Also render assets/portraits_preview.png contact sheet.",
    )
    args = parser.parse_args()

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    pairs: list[tuple[str, Image.Image, Image.Image]] = []
    remastered_map: dict[str, Image.Image] = {}

    with tempfile.TemporaryDirectory() as tmpdir_str:
        tmpdir = pathlib.Path(tmpdir_str)
        for key, vanilla_rel, mod_rels in PORTRAITS:
            override = find_custom_override(key)
            vanilla_img = load_vanilla_dds(HOI4_ROOT / vanilla_rel, tmpdir, key)
            if override is not None:
                src_img = Image.open(override).convert("RGBA")
                src_label = f"custom:{override.name}"
                remastered = finish_custom_portrait(src_img)
            else:
                src_img = vanilla_img
                src_label = "vanilla-remaster"
                remastered = remaster_portrait(src_img)
            for idx, mod_rel in enumerate(mod_rels):
                save_dds_uncompressed(remastered, MOD_ROOT / mod_rel, tmpdir, f"{key}_{idx}")

            if args.preview:
                pairs.append((key, vanilla_img, remastered))
            remastered_map[key] = remastered
            print(f"OK {key} ({src_label}) -> {', '.join(mod_rels)}")

    if args.preview:
        build_preview_sheet(pairs)
        print(f"Preview: {PREVIEW_PATH}")
    build_thumbnail(remastered_map)
    print(f"Thumbnail: {THUMBNAIL_PATH}")


if __name__ == "__main__":
    main()
