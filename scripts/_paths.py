"""Portable path discovery for HOI4 installation and Paradox Launcher user data."""

import os
import pathlib

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent


def find_hoi4_root() -> pathlib.Path:
    """Resolve HOI4 game root from HOI4_ROOT env var or standard cross-platform locations."""
    env_val = os.environ.get("HOI4_ROOT")
    if env_val:
        return pathlib.Path(env_val)

    home = pathlib.Path.home()
    candidates = [
        home / "Games/Steam/steamapps/common/Hearts of Iron IV",
        home / ".local/share/Steam/steamapps/common/Hearts of Iron IV",
        home / ".steam/steam/steamapps/common/Hearts of Iron IV",
        home / "Library/Application Support/Steam/steamapps/common/Hearts of Iron IV",
        pathlib.Path("C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV"),
    ]
    for candidate in candidates:
        if candidate.is_dir():
            return candidate
    return candidates[0]


def find_launcher_data_dir() -> pathlib.Path:
    """Resolve Paradox HOI4 user data directory via HOI4_USER_DATA or standard OS paths."""
    env_val = os.environ.get("HOI4_USER_DATA")
    if env_val:
        return pathlib.Path(env_val)

    home = pathlib.Path.home()
    candidates = [
        home / ".local/share/Paradox Interactive/Hearts of Iron IV",
        home / "Documents/Paradox Interactive/Hearts of Iron IV",
        home / ".local/share/Steam/steamapps/compatdata/394360/pfx/drive_c/users/steamuser/Documents/Paradox Interactive/Hearts of Iron IV",
    ]
    for candidate in candidates:
        if candidate.is_dir():
            return candidate
    return candidates[0]
