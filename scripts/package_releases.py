#!/usr/bin/env python3
"""Build both distribution archives in dist/: Pure Ironman Standalone and Concert of Powers Extension."""

import pathlib
import zipfile

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
MOD_ROOT = PROJECT_ROOT / "mod"
COP_EXT_ROOT = PROJECT_ROOT / "cop_extension"
DIST_DIR = PROJECT_ROOT / "dist"


def add_tree(zf: zipfile.ZipFile, src_dir: pathlib.Path, arc_prefix: str, skip: set[str] | None = None) -> int:
    count = 0
    for p in sorted(src_dir.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(src_dir).as_posix()
        if skip and rel in skip:
            continue
        zf.write(p, f"{arc_prefix}/{rel}")
        count += 1
    return count


def build_ironman_standalone() -> pathlib.Path:
    out_zip = DIST_DIR / "Ironclad_Ironman_Standalone.zip"
    root_folder = "ironclad_ironman"
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        n = add_tree(zf, MOD_ROOT, root_folder)
        zf.write(PROJECT_ROOT / "README.md", f"{root_folder}/README.md")
        zf.write(PROJECT_ROOT / "LICENSE", f"{root_folder}/LICENSE")
        n += 2
        names = set(zf.namelist())
        assert f"{root_folder}/gfx/interface/cop_topbar_chancellery.dds" not in names, (
            "CoP file must NOT be inside Ironclad_Ironman_Standalone.zip!"
        )
    print(f"OK {out_zip.name}: {n} files ({out_zip.stat().st_size / 1024:.1f} KiB)")
    return out_zip


def build_cop_extension() -> pathlib.Path:
    out_zip = DIST_DIR / "Ironclad_CoP_Extension.zip"
    root_folder = "ironclad_cop_extension"
    overridden = {
        p.relative_to(COP_EXT_ROOT).as_posix()
        for p in COP_EXT_ROOT.rglob("*")
        if p.is_file()
    }
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        n = add_tree(zf, MOD_ROOT, root_folder, skip=overridden)
        n += add_tree(zf, COP_EXT_ROOT, root_folder)
        zf.write(PROJECT_ROOT / "README.md", f"{root_folder}/README.md")
        zf.write(PROJECT_ROOT / "LICENSE", f"{root_folder}/LICENSE")
        n += 2
        names = set(zf.namelist())
        assert f"{root_folder}/gfx/interface/cop_topbar_chancellery.dds" in names, (
            "Missing CoP chancellery button in Ironclad_CoP_Extension.zip!"
        )
    print(f"OK {out_zip.name}: {n} files ({out_zip.stat().st_size / 1024:.1f} KiB)")
    return out_zip


def main() -> None:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    build_ironman_standalone()
    build_cop_extension()


if __name__ == "__main__":
    main()
