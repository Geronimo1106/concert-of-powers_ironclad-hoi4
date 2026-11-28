#!/usr/bin/env python3
"""Master build runner: rebuilds all mod assets from Vanilla HOI4 and verifies Ironman."""

import pathlib
import subprocess
import sys

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent

STEPS = [
    "build_ui_tweaks.py",
    "build_crisp_borders.py",
    "build_colored_buttons.py",
    "build_ui_icons.py",
    "build_audio_tweaks.py",
    "build_portraits.py",
    "verify_ironman.py",
]


def main() -> int:
    for script_name in STEPS:
        script_path = SCRIPTS_DIR / script_name
        print(f"=== Running {script_name} ===")
        subprocess.run([sys.executable, str(script_path)], check=True)
    print("=== ALL BUILD & VERIFICATION STEPS SUCCEEDED ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
