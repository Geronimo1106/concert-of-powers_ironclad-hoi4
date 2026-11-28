#!/usr/bin/env python3
"""Automated Ironman, playset conflict, DDS, localisation, GUI, and descriptor verification."""

import codecs
import os
import pathlib
import re
import sqlite3
import subprocess
import sys

HOI4_ROOT = pathlib.Path(
    os.environ.get(
        "HOI4_ROOT",
        "/home/gero/Games/Steam/steamapps/common/Hearts of Iron IV",
    )
)
PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
MOD_ROOT = PROJECT_ROOT / "mod"
LAUNCHER_MOD = (
    pathlib.Path.home()
    / ".local/share/Paradox Interactive/Hearts of Iron IV/mod/hoi4_vanilla_plus_ironman.mod"
)
LAUNCHER_DB = (
    pathlib.Path.home()
    / ".local/share/Paradox Interactive/Hearts of Iron IV/launcher-v2.sqlite"
)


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


def check_checksum_manifest() -> list[str]:
    rules = parse_checksum_manifest(HOI4_ROOT / "checksum_manifest.txt")
    violations: list[str] = []
    for p in sorted(MOD_ROOT.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(MOD_ROOT).as_posix()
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
    assert not violations, f"Checksum manifest violations: {violations}"
    print(f"PASS Checksum Manifest: 0 violations across {len(rules)} rules")
    return [p.relative_to(MOD_ROOT).as_posix() for p in sorted(MOD_ROOT.rglob("*")) if p.is_file()]


def check_playset_conflicts(mod_rel_files: list[str]) -> None:
    if not LAUNCHER_DB.is_file():
        print(f"SKIP Playset Conflict: launcher DB not found at {LAUNCHER_DB}")
        return
    con = sqlite3.connect(f"file:{LAUNCHER_DB}?mode=ro", uri=True)
    cur = con.cursor()
    cur.execute(
        """
        SELECT m.displayName, m.dirPath
        FROM playsets p
        JOIN playsets_mods pm ON p.id = pm.playsetId
        JOIN mods m ON m.id = pm.modId
        WHERE lower(p.name) = 'immersive' AND pm.enabled = 1
        ORDER BY pm.position
        """
    )
    mods = cur.fetchall()
    con.close()
    assert len(mods) > 0, "No enabled mods found in 'Immersive' playset"

    mod_set = set(mod_rel_files)
    collisions: list[str] = []
    for name, dir_path in mods:
        mdir = pathlib.Path(dir_path)
        if not mdir.is_dir():
            continue
        for f in mdir.rglob("*"):
            if not f.is_file():
                continue
            rel = f.relative_to(mdir).as_posix()
            if rel in mod_set and rel not in ("descriptor.mod", "thumbnail.png"):
                collisions.append(f"{rel} collides with '{name}'")
    assert not collisions, f"Playset collisions: {collisions}"
    print(f"PASS Playset Conflict: 0 collisions across {len(mods)} enabled mods in 'Immersive'")


def identify_dims(path: pathlib.Path) -> tuple[int, int]:
    out = subprocess.check_output(["magick", "identify", "-format", "%w %h", str(path)], text=True).strip()
    w_s, h_s = out.split()
    return int(w_s), int(h_s)


def check_dds_assets() -> None:
    dds_files = sorted(MOD_ROOT.rglob("*.dds"))
    assert len(dds_files) > 0, "No .dds files found in mod/"
    hitler_file = MOD_ROOT / "gfx/leaders/GER/portrait_GER_adolf_hitler.dds"
    assert not hitler_file.exists(), "portrait_GER_adolf_hitler.dds must NOT exist"
    assert not (MOD_ROOT / "gfx/leaders/JAP").exists(), "mod/gfx/leaders/JAP must NOT exist (Hirohito stays Vanilla)"

    leaders_count = 0
    toolbar_count = 0
    terrain_count = 0
    for dds in dds_files:
        rel = dds.relative_to(MOD_ROOT).as_posix()
        w, h = identify_dims(dds)
        if rel.startswith("gfx/leaders/"):
            assert (w, h) == (156, 210), f"{rel}: expected 156x210, got {w}x{h}"
            leaders_count += 1
        elif rel.startswith("gfx/interface/topbar/toolbar/"):
            assert (w, h) == (110, 41), f"{rel}: expected 110x41, got {w}x{h}"
            toolbar_count += 1
        elif rel.startswith("map/terrain/"):
            vw, vh = identify_dims(HOI4_ROOT / rel)
            assert (w, h) == (vw, vh), f"{rel}: expected {vw}x{vh}, got {w}x{h}"
            terrain_count += 1
    print(
        f"PASS DDS Validation: {leaders_count} portraits (156x210), "
        f"{toolbar_count} toolbar buttons (110x41), {terrain_count} terrain borders (vanilla match)"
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
    assert len(gui_files) == 15, f"Expected 15 .gui files, got {len(gui_files)}"
    for gui in gui_files:
        text = gui.read_text(encoding="utf-8")
        opens = closes = 0
        for line in text.splitlines():
            code = line.split("#", 1)[0]
            opens += code.count("{")
            closes += code.count("}")
        assert opens == closes and opens > 0, f"{gui.name} brace mismatch ({opens} vs {closes})"
    print(f"PASS GUI Validation: {len(gui_files)} .gui files with balanced braces")


def check_descriptors() -> None:
    desc = MOD_ROOT / "descriptor.mod"
    thumb = MOD_ROOT / "thumbnail.png"
    assert desc.is_file(), f"Missing {desc}"
    assert thumb.is_file(), f"Missing {thumb}"
    assert LAUNCHER_MOD.is_file(), f"Missing {LAUNCHER_MOD}"

    desc_txt = desc.read_text(encoding="utf-8")
    lmod_txt = LAUNCHER_MOD.read_text(encoding="utf-8")
    assert 'supported_version="1.20.*"' in desc_txt
    assert 'supported_version="1.20.*"' in lmod_txt
    m = re.search(r'^path="([^"]+)"$', lmod_txt, re.M)
    assert m and pathlib.Path(m.group(1)) == MOD_ROOT, f"Invalid path in {LAUNCHER_MOD}"
    print("PASS Descriptors & Thumbnail: descriptor.mod, launcher .mod path, and thumbnail.png valid")


def main() -> int:
    mod_rel_files = check_checksum_manifest()
    check_playset_conflicts(mod_rel_files)
    check_dds_assets()
    check_localisation()
    check_gui_files()
    check_descriptors()
    print("ALL CHECKS PASSED: 100% Ironman & Achievement compatible!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
