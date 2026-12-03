# Projektregeln: Konzert der Mächte: Ironclad (`concert-of-powers_ironclad-hoi4`)

## 1. Saubere 2-Release-Trennung (`mod/` vs. `cop_extension/`)
- **`mod/` (Release 1 — `Ironclad_Ironman_Standalone.zip`):**
  - 100 % reine Ironman- & Achievement-Standalone-Mod für *Hearts of Iron IV* (`v1.20.*`).
  - Darf **keine** Dateien enthalten, die unter `checksum_manifest.txt` fallen (`common/`, `events/`, `history/`, `map/*.txt|*.map|*.bmp|*.csv`), und **keine** CoP-spezifischen Zusatzdateien (z. B. `cop_topbar_chancellery.dds`).
- **`cop_extension/` (Release 2 — `Ironclad_CoP_Extension.zip`):**
  - Enthält ausschließlich den visuellen CoP-Overlay (`descriptor.mod` mit `dependencies` + `gfx/interface/cop_topbar_chancellery.dds`) und wird beim Packaging über `mod/` gelegt.

## 2. Schutz der Kern-Mod (`NotRin7/concert-of-powers-hoi4`)
- Niemals Layout-, Skript- oder Gameplay-Dateien der Kern-Mod überschreiben — insbesondere verboten sind in `mod/` wie in `cop_extension/`:
  - `interface/alerts.gui`
  - `interface/frontendmainview.gui`
  - `interface/zz_eu_diplomacy.gui`
  - `interface/zz_eu_diplomacy.gfx`
  - `gfx/interface/topbar/background_extended.dds`

## 3. Unberührte Assets
- **Kaiser Hirohito** (`gfx/leaders/JAP/`) bleibt Vanilla.
- **`GER_adolf_hitler`** (`gfx/leaders/GER/portrait_GER_adolf_hitler.dds`) bleibt unberührt, damit externe Portrait-Packs konfliktfrei greifen.

## 4. Build-, Packaging- & Validierungs-Workflow
- Nach Änderungen immer prüfen und paketieren mit:
  - `python3 scripts/verify_ironman.py` (lokal gegen Vanilla HOI4 + Playset + CoP)
  - `HOI4_CI_NO_GAME=1 python3 scripts/verify_ironman.py` (CI ohne Spielinstallation)
  - `python3 scripts/package_releases.py` (erzeugt beide ZIP-Releases in `dist/`)
- Alle Assets lassen sich reproduzierbar neu erzeugen über `python3 scripts/build_all.py`.
