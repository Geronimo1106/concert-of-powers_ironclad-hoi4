#!/usr/bin/env python3
"""Generate Ironman-safe UI/QoL .gui tweaks from HOI4 v1.20 vanilla files."""

import os
import pathlib
import re

HOI4_ROOT = pathlib.Path(
    os.environ.get(
        "HOI4_ROOT",
        "/home/gero/Games/Steam/steamapps/common/Hearts of Iron IV",
    )
)
PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
HOI4_INTERFACE = HOI4_ROOT / "interface"
MOD_INTERFACE = PROJECT_ROOT / "mod/interface"

TARGET_FILES = [
    "airwingreorganization.gui",
    "battleplantools.gui",
    "command_character_view.gui",
    "countryarmyview.gui",
    "countryconstructionsview.gui",
    "countrydecisionview.gui",
    "countrydeploymentview.gui",
    "countrydiplomacyview.gui",
    "countryintelligenceagencyview.gui",
    "countrylogisticsview.gui",
    "countryoccupationview.gui",
    "countryofficercorpview.gui",
    "countrypoliticsview.gui",
    "countryproductionlineview.gui",
    "countrystateview.gui",
    "countrytechnologyview.gui",
    "countrytradeview.gui",
    "detailedwindows.gui",
    "divisiondesignerview.gui",
    "equipmentdesignerview.gui",
    "equipmentoverview.gui",
    "frontendgamesetupview.gui",
    "menubar.gui",
    "nationalfocusview.gui",
    "naval_strategic_region_view.gui",
    "naviesview.gui",
    "operationoverview.gui",
    "peaceconferencewindow.gui",
    "plane_designer_view.gui",
    "popupwindow.gui",
    "powerbalanceview.gui",
    "strategicairview.gui",
    "tank_designer_view.gui",
    "unitview.gui",
]


def count_braces(text: str) -> tuple[int, int]:
    """Count opening and closing braces ignoring # line comments."""
    opens = 0
    closes = 0
    for line in text.splitlines():
        code = line.split("#", 1)[0]
        opens += code.count("{")
        closes += code.count("}")
    return opens, closes


def transform_gui(text: str) -> tuple[str, int, int]:
    """Speed up drawer animations and boost scroll_wheel_factor safely."""
    anim_changes = 0
    scroll_changes = 0
    out_lines = []

    for line in text.splitlines(keepends=True):
        code, sep, comment = line.partition("#")
        new_code = code

        # Replace animation_time = 200 or 300 with 90
        def _anim_repl(m: re.Match[str]) -> str:
            nonlocal anim_changes
            val = int(m.group(1))
            if val in (200, 300):
                anim_changes += 1
                return f"animation_time = 90"
            return m.group(0)

        new_code = re.sub(r"animation_time\s*=\s*(\d+)", _anim_repl, new_code)

        # Boost scroll_wheel_factor if 0 < val < 65
        def _scroll_repl(m: re.Match[str]) -> str:
            nonlocal scroll_changes
            val = int(m.group(1))
            if 0 < val < 65:
                scroll_changes += 1
                return "scroll_wheel_factor = 65"
            return m.group(0)

        new_code = re.sub(r"scroll_wheel_factor\s*=\s*(-?\d+)", _scroll_repl, new_code)
        out_lines.append(new_code + sep + comment)

    return "".join(out_lines), anim_changes, scroll_changes


def main() -> None:
    MOD_INTERFACE.mkdir(parents=True, exist_ok=True)
    for filename in TARGET_FILES:
        src = HOI4_INTERFACE / filename
        dst = MOD_INTERFACE / filename
        raw = src.read_text(encoding="utf-8")
        src_open, src_close = count_braces(raw)
        if src_open != src_close:
            raise RuntimeError(f"Vanilla brace mismatch in {filename}: {src_open} vs {src_close}")

        transformed, anims, scrolls = transform_gui(raw)
        dst_open, dst_close = count_braces(transformed)
        if (dst_open, dst_close) != (src_open, src_close):
            raise RuntimeError(f"Transformed brace mismatch in {filename}")

        dst.write_text(transformed, encoding="utf-8")
        print(f"OK {filename}: animation_time->{anims}x, scroll_wheel_factor->{scrolls}x (braces={dst_open})")


if __name__ == "__main__":
    main()
