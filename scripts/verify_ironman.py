#!/usr/bin/env python3
"""Automated Ironman, CoP Extension, playset conflict, DDS, loc, GUI, and audio verification."""

import argparse
import codecs
import os
import pathlib
import re
import sqlite3
import struct
import sys

from _paths import PROJECT_ROOT, find_hoi4_root, find_launcher_data_dir

HOI4_ROOT = find_hoi4_root()
MOD_ROOT = PROJECT_ROOT / "mod"
COP_EXT_ROOT = PROJECT_ROOT / "cop_extension"
COP_ROOT = PROJECT_ROOT.parent / "concert-of-powers-hoi4"
LAUNCHER_DATA_DIR = find_launcher_data_dir()
LAUNCHER_MOD_DIR = LAUNCHER_DATA_DIR / "mod"
LAUNCHER_DB = LAUNCHER_DATA_DIR / "launcher-v2.sqlite"

# Fallback rules matching HOI4 v1.20 checksum_manifest.txt for CI without game install
FALLBACK_MANIFEST_RULES: list[tuple[str, bool, str]] = [
    ("common", True, ".txt"),
    ("common", True, ".lua"),
    ("events", True, ".txt"),
    ("history", True, ".txt"),
    ("map", True, ".txt"),
    ("map", True, ".map"),
    ("map", True, ".bmp"),
    ("map", True, ".csv"),
]

EXPECTED_BORDER_DIMS: dict[str, tuple[int, int]] = {
    "map/terrain/border_country_0.dds": (256, 128),
    "map/terrain/border_country_1.dds": (128, 64),
    "map/terrain/border_country_2.dds": (64, 32),
    "map/terrain/border_province_0.dds": (64, 32),
    "map/terrain/border_province_1.dds": (32, 16),
    "map/terrain/border_province_2.dds": (16, 8),
    "map/terrain/border_state_0.dds": (128, 64),
    "map/terrain/border_state_1.dds": (64, 32),
    "map/terrain/border_state_2.dds": (32, 16),
    "map/terrain/border_impassable_0.dds": (128, 64),
    "map/terrain/border_impassable_1.dds": (64, 32),
    "map/terrain/border_impassable_2.dds": (32, 16),
    "map/terrain/border_sea_0.dds": (64, 32),
    "map/terrain/border_sea_1.dds": (32, 16),
    "map/terrain/border_sea_2.dds": (16, 8),
    "map/terrain/border_sea_region_0.dds": (64, 32),
    "map/terrain/border_sea_region_1.dds": (32, 16),
    "map/terrain/border_sea_region_2.dds": (16, 8),
}

EXPECTED_IFACE_DDS_DIMS: dict[str, tuple[int, int]] = {
    "gfx/interface/topbar/armyoverview_button.dds": (76, 38),
    "gfx/interface/topbar/navyoverview_button.dds": (76, 38),
    "gfx/interface/topbar/airoverview_button.dds": (76, 38),
    "gfx/interface/topbar/speed_step.dds": (84, 10),
    "gfx/interface/buildings/building_icon_strip.dds": (1426, 46),
    "gfx/interface/resources_strip.dds": (189, 27),
}

COP_ONLY_FILES: set[str] = {
    "gfx/interface/cop_topbar_chancellery.dds",
}

FORBIDDEN_COP_CORE_FILES: set[str] = {
    "interface/alerts.gui",
    "interface/frontendmainview.gui",
    "interface/zz_eu_diplomacy.gui",
    "interface/zz_eu_diplomacy.gfx",
    "gfx/interface/topbar/background_extended.dds",
}


def parse_checksum_manifest(path: pathlib.Path) -> list[tuple[str, bool, str]]:
    """Parse checksum_manifest.txt into (dir_prefix, recursive, extension) rules."""
    rules: list[tuple[str, bool, str]] = []
    cur: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line == "directory":
            if cur:
                rules.append(
                    (
                        cur["name"].strip("/"),
                        cur.get("sub_directories", "no").lower() == "yes",
                        cur["file_extension"].lower(),
                    )
                )
            cur = {}
        elif "=" in line:
            k, v = [p.strip() for p in line.split("=", 1)]
            cur[k] = v
    if cur:
        rules.append(
            (
                cur["name"].strip("/"),
                cur.get("sub_directories", "no").lower() == "yes",
                cur["file_extension"].lower(),
            )
        )
    return rules


def check_checksum_manifest_for_dir(
    root: pathlib.Path, rules: list[tuple[str, bool, str]], label: str
) -> list[str]:
    violations: list[str] = []
    rel_files: list[str] = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        rel_files.append(rel)
        ext = p.suffix.lower()
        for dir_prefix, recursive, rule_ext in rules:
            if ext != rule_ext:
                continue
            if recursive:
                if rel.startswith(dir_prefix + "/"):
                    violations.append(f"{rel} matches rule ({dir_prefix}, recursive, {rule_ext})")
            else:
                if pathlib.PurePosixPath(rel).parent.as_posix() == dir_prefix:
                    violations.append(f"{rel} matches rule ({dir_prefix}, flat, {rule_ext})")
    assert not violations, f"{label} checksum manifest violations: {violations}"
    return rel_files


def check_checksum_manifest(ci_mode: bool) -> tuple[list[str], list[str]]:
    manifest_path = HOI4_ROOT / "checksum_manifest.txt"
    if manifest_path.is_file():
        rules = parse_checksum_manifest(manifest_path)
        source_label = "checksum_manifest.txt"
    elif ci_mode:
        rules = FALLBACK_MANIFEST_RULES
        source_label = "v1.20 fallback rules"
    else:
        raise AssertionError(f"Missing checksum_manifest.txt at {manifest_path}")

    mod_rel_files = check_checksum_manifest_for_dir(MOD_ROOT, rules, "mod/")
    assert COP_EXT_ROOT.is_dir(), f"Missing CoP extension directory: {COP_EXT_ROOT}"
    cop_ext_rel_files = check_checksum_manifest_for_dir(COP_EXT_ROOT, rules, "cop_extension/")
    print(f"PASS Checksum Manifest ({source_label}): 0 violations in mod/ & cop_extension/")
    return mod_rel_files, cop_ext_rel_files


def check_conflicts(mod_rel_files: list[str], cop_ext_rel_files: list[str], ci_mode: bool) -> None:
    mod_set = set(mod_rel_files)
    cop_ext_set = set(cop_ext_rel_files)

    # Pure mod/ must NOT contain any CoP-only files or forbidden CoP core files
    leaked_cop_only = sorted(mod_set & COP_ONLY_FILES)
    assert not leaked_cop_only, f"CoP-only files leaked into pure Ironman mod/: {leaked_cop_only}"
    forbidden_in_mod = sorted(mod_set & FORBIDDEN_COP_CORE_FILES)
    assert not forbidden_in_mod, f"Forbidden CoP core files found in mod/: {forbidden_in_mod}"
    forbidden_in_ext = sorted(cop_ext_set & FORBIDDEN_COP_CORE_FILES)
    assert not forbidden_in_ext, f"Forbidden CoP core files found in cop_extension/: {forbidden_in_ext}"
    print(
        f"PASS Purity & Core Protection: 0 CoP-only files in mod/, "
        f"0 protected CoP core files touched ({len(FORBIDDEN_COP_CORE_FILES)} guarded)"
    )

    if not ci_mode and COP_ROOT.is_dir():
        cop_collisions = []
        for f in COP_ROOT.rglob("*"):
            if not f.is_file() or ".git" in f.parts:
                continue
            rel = f.relative_to(COP_ROOT).as_posix()
            if rel in mod_set and rel not in ("descriptor.mod", "thumbnail.png"):
                cop_collisions.append(rel)
        assert not cop_collisions, f"Pure mod/ collides with Concert of Powers: {cop_collisions}"
        print("PASS Concert of Powers Compatibility: 0 collisions with pure mod/")

    if ci_mode or not LAUNCHER_DB.is_file():
        print("SKIP Playset Conflict: CI mode or launcher DB not present")
        return

    con = sqlite3.connect(f"file:{LAUNCHER_DB}?mode=ro", uri=True)
    cur = con.cursor()
    target_playset = os.environ.get("HOI4_PLAYSET", "").strip().lower()
    if target_playset:
        cur.execute(
            """
            SELECT p.name, m.displayName, m.dirPath
            FROM playsets p
            JOIN playsets_mods pm ON p.id = pm.playsetId
            JOIN mods m ON m.id = pm.modId
            WHERE lower(p.name) = ? AND pm.enabled = 1
            ORDER BY pm.position
            """,
            (target_playset,),
        )
    else:
        cur.execute(
            """
            SELECT p.name, m.displayName, m.dirPath
            FROM playsets p
            JOIN playsets_mods pm ON p.id = pm.playsetId
            JOIN mods m ON m.id = pm.modId
            WHERE p.isActive = 1 AND pm.enabled = 1
            ORDER BY pm.position
            """
        )
    rows = cur.fetchall()
    con.close()
    if not rows:
        print("SKIP Playset Conflict: no active playset or enabled mods found")
        return

    playset_name = rows[0][0]
    other_mods_checked = 0
    collisions: list[str] = []
    for _pname, name, dir_path in rows:
        mdir = pathlib.Path(dir_path)
        if not mdir.is_dir() or mdir.resolve() == MOD_ROOT.resolve():
            continue
        other_mods_checked += 1
        for f in mdir.rglob("*"):
            if not f.is_file():
                continue
            rel = f.relative_to(mdir).as_posix()
            if rel in mod_set and rel not in ("descriptor.mod", "thumbnail.png"):
                collisions.append(f"{rel} collides with '{name}'")
    assert not collisions, f"Playset collisions: {collisions}"
    print(f"PASS Playset Conflict: 0 collisions across {other_mods_checked} other mods in active playset '{playset_name}'")


def read_dds_dims(path: pathlib.Path) -> tuple[int, int]:
    """Read pixel width & height directly from the 128-byte DDS header."""
    header = path.read_bytes()[:128]
    if len(header) < 128:
        raise AssertionError(f"{path}: file smaller than 128-byte DDS header")
    magic, size, _flags, height, width, _pitch, _depth, _mips = struct.unpack_from(
        "<4sIIIIIII", header, 0
    )
    if magic != b"DDS " or size != 124:
        raise AssertionError(f"{path}: invalid DDS header magic={magic!r}, size={size}")
    return width, height


def check_dds_assets(ci_mode: bool) -> None:
    dds_files = sorted(MOD_ROOT.rglob("*.dds"))
    assert len(dds_files) > 0, "No .dds files found in mod/"
    hitler_file = MOD_ROOT / "gfx/leaders/GER/portrait_GER_adolf_hitler.dds"
    assert not hitler_file.exists(), "portrait_GER_adolf_hitler.dds must NOT exist"
    assert not (MOD_ROOT / "gfx/leaders/JAP").exists(), "mod/gfx/leaders/JAP must NOT exist (Hirohito stays Vanilla)"

    leaders_count = 0
    toolbar_count = 0
    iface_count = 0
    terrain_count = 0
    for dds in dds_files:
        rel = dds.relative_to(MOD_ROOT).as_posix()
        w, h = read_dds_dims(dds)
        if rel.startswith("gfx/leaders/"):
            assert (w, h) == (156, 210), f"{rel}: expected 156x210, got {w}x{h}"
            leaders_count += 1
        elif rel.startswith("gfx/interface/topbar/toolbar/"):
            assert (w, h) == (110, 41), f"{rel}: expected 110x41, got {w}x{h}"
            toolbar_count += 1
        elif rel in EXPECTED_IFACE_DDS_DIMS:
            ew, eh = EXPECTED_IFACE_DDS_DIMS[rel]
            assert (w, h) == (ew, eh), f"{rel}: expected {ew}x{eh}, got {w}x{h}"
            iface_count += 1
        elif rel.startswith("map/terrain/"):
            vanilla_dds = HOI4_ROOT / rel
            if not ci_mode and vanilla_dds.is_file():
                vw, vh = read_dds_dims(vanilla_dds)
            else:
                assert rel in EXPECTED_BORDER_DIMS, f"Unexpected terrain DDS: {rel}"
                vw, vh = EXPECTED_BORDER_DIMS[rel]
            assert (w, h) == (vw, vh), f"{rel}: expected {vw}x{vh}, got {w}x{h}"
            terrain_count += 1
        else:
            raise AssertionError(f"Unexpected .dds path in mod/: {rel}")
    assert iface_count == len(EXPECTED_IFACE_DDS_DIMS), (
        f"Expected {len(EXPECTED_IFACE_DDS_DIMS)} interface DDS files, found {iface_count}"
    )

    chancellery_dds = COP_EXT_ROOT / "gfx/interface/cop_topbar_chancellery.dds"
    assert chancellery_dds.is_file(), f"Missing CoP overlay texture: {chancellery_dds}"
    cw, ch = read_dds_dims(chancellery_dds)
    assert (cw, ch) == (110, 41), f"cop_topbar_chancellery.dds: expected 110x41, got {cw}x{ch}"

    print(
        f"PASS DDS Validation: {leaders_count} portraits (156x210), "
        f"{toolbar_count} toolbar buttons (110x41), {iface_count} UI icons, "
        f"{terrain_count} terrain borders + CoP chancellery button (110x41)"
    )


def check_localisation() -> None:
    yml_files = sorted((MOD_ROOT / "localisation").rglob("*.yml"))
    assert len(yml_files) > 0, "No .yml files found in mod/localisation/"
    for yml in yml_files:
        raw = yml.read_bytes()
        assert raw.startswith(codecs.BOM_UTF8), f"{yml} missing UTF-8 BOM"
        text = raw.decode("utf-8-sig")
        lines = [ln for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
        assert lines and lines[0].strip() == "l_german:", f"{yml} must start with l_german:"
        for idx, ln in enumerate(lines[1:], start=2):
            assert re.match(r"^\s+[A-Za-z0-9_.:]+\s*:\d*\s+\".*\"$", ln), f"{yml} syntax error line {idx}: {ln}"
    print(f"PASS Localisation: {len(yml_files)} .yml file(s) valid UTF-8 BOM + l_german:")


def check_gui_files() -> None:
    gui_files = sorted((MOD_ROOT / "interface").glob("*.gui"))
    assert len(gui_files) >= 30, f"Expected >= 30 .gui files, got {len(gui_files)}"
    assert not (MOD_ROOT / "interface/alerts.gui").exists(), "alerts.gui must NOT exist (CoP compatibility)"
    for gui in gui_files:
        text = gui.read_text(encoding="utf-8")
        opens = closes = 0
        for line in text.splitlines():
            code = line.split("#", 1)[0]
            opens += code.count("{")
            closes += code.count("}")
        assert opens == closes and opens > 0, f"{gui.name} brace mismatch ({opens} vs {closes})"
    print(f"PASS GUI Validation: {len(gui_files)} .gui files with balanced braces")


def check_audio_files() -> None:
    wav_files = sorted((MOD_ROOT / "sound").rglob("*.wav"))
    assert len(wav_files) == 4, f"Expected 4 alert .wav files, got {len(wav_files)}"
    for wav in wav_files:
        hdr = wav.read_bytes()[:12]
        assert len(hdr) == 12 and hdr[:4] == b"RIFF" and hdr[8:12] == b"WAVE", f"Invalid WAV header: {wav}"
        assert wav.stat().st_size > 1024, f"WAV file suspiciously small: {wav}"
    print(f"PASS Audio Validation: {len(wav_files)} alert .wav files valid RIFF/WAVE")


def check_descriptors(ci_mode: bool) -> None:
    desc = MOD_ROOT / "descriptor.mod"
    cop_desc = COP_EXT_ROOT / "descriptor.mod"
    thumb = MOD_ROOT / "thumbnail.png"
    assert desc.is_file(), f"Missing {desc}"
    assert cop_desc.is_file(), f"Missing {cop_desc}"
    assert thumb.is_file(), f"Missing {thumb}"

    assert 'supported_version="1.20.*"' in desc.read_text(encoding="utf-8")
    cop_desc_txt = cop_desc.read_text(encoding="utf-8")
    assert 'supported_version="1.20.*"' in cop_desc_txt
    assert "dependencies=" in cop_desc_txt

    if ci_mode or not LAUNCHER_MOD_DIR.is_dir():
        print("PASS Descriptors & Thumbnail: mod/ & cop_extension/ descriptors + thumbnail.png valid")
        return

    matched_mods: list[pathlib.Path] = []
    for mod_file in sorted(LAUNCHER_MOD_DIR.glob("*.mod")):
        lmod_txt = mod_file.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r'^path="([^"]+)"$', lmod_txt, re.M)
        if m and pathlib.Path(m.group(1)).resolve() == MOD_ROOT.resolve():
            assert 'supported_version="1.20.*"' in lmod_txt, f"Invalid supported_version in {mod_file}"
            matched_mods.append(mod_file)

    if matched_mods:
        print(
            f"PASS Descriptors & Thumbnail: mod/, cop_extension/, thumbnail.png, "
            f"and {len(matched_mods)} local launcher descriptor(s) valid"
        )
    else:
        print("PASS Descriptors & Thumbnail: mod/ & cop_extension/ valid (no local launcher .mod registered)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Ironman compatibility, CoP extension, and mod assets.")
    parser.add_argument("--ci", action="store_true", help="Run without local HOI4 installation.")
    args = parser.parse_args()
    ci_mode = args.ci or os.environ.get("HOI4_CI_NO_GAME", "") == "1"

    mod_rel_files, cop_ext_rel_files = check_checksum_manifest(ci_mode)
    check_conflicts(mod_rel_files, cop_ext_rel_files, ci_mode)
    check_dds_assets(ci_mode)
    check_localisation()
    check_gui_files()
    check_audio_files()
    check_descriptors(ci_mode)
    print("ALL CHECKS PASSED: Pure Ironman Standalone & Concert of Powers Extension verified!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
