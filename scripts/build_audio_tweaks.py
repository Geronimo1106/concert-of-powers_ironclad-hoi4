#!/usr/bin/env python3
"""Enhance critical vanilla alert WAVs for clearer situational awareness without clipping."""

import os
import pathlib
import subprocess

HOI4_ROOT = pathlib.Path(
    os.environ.get(
        "HOI4_ROOT",
        "/home/gero/Games/Steam/steamapps/common/Hearts of Iron IV",
    )
)
PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
HOI4_SOUND_MENU = HOI4_ROOT / "sound/menu"
MOD_SOUND_MENU = PROJECT_ROOT / "mod/sound/menu"

# filename -> (gain_db, eq_gain_db)
ALERTS: dict[str, tuple[str, str]] = {
    "high_alert_01.wav": ("+4.0dB", "3.5"),
    "naval_alert_01.wav": ("+3.0dB", "3.0"),
    "supply_alert_01.wav": ("+2.5dB", "2.5"),
    "alert_air_01.wav": ("+2.5dB", "2.5"),
}


def main() -> None:
    MOD_SOUND_MENU.mkdir(parents=True, exist_ok=True)
    for fname, (gain, eq_gain) in ALERTS.items():
        src = HOI4_SOUND_MENU / fname
        dst = MOD_SOUND_MENU / fname
        if not src.is_file():
            raise FileNotFoundError(f"Missing vanilla alert sound: {src}")
        af = f"equalizer=f=2200:t=q:w=1.2:g={eq_gain},volume={gain},alimiter=limit=0.92"
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-loglevel",
                "error",
                "-i",
                str(src),
                "-af",
                af,
                "-c:a",
                "pcm_s16le",
                str(dst),
            ],
            check=True,
        )
        print(f"OK {fname} ({dst.stat().st_size}B)")


if __name__ == "__main__":
    main()
