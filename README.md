# Konzert der Mächte: Ironclad — Porträts, Karte & UI (HOI4 v1.20.*)
### Concert of Powers: Ironclad — Standalone Ironman Visuals & Companion Extension

> **100 % Ironman- & Achievement-kompatibel (`v1.0.0`)** — funktioniert sowohl **eigenständig (Standalone)** für Achievements als auch ohne jede Dateikollision als **Visual-Extension** für [**Konzert der Mächte (Concert of Powers)**](https://github.com/NotRin7/concert-of-powers-hoi4)!
> Berührt **keine** Dateien aus `checksum_manifest.txt` (`common/`, `events/`, `history/`, `map/*.txt|*.map|*.bmp|*.csv`).

---

## 🇩🇪 Überblick & Alle Features

### 1. Porträts (`mod/gfx/leaders/`, `156×210` Uncompressed 32-Bit DDS)
* **Neue DLC-Stil-Porträts (Hirohito-DLC-Look):**
  * **König Zog I.** (`ALB`) — im hellen Studio-Stil anhand historischer Vorlage (inkl. vollständiger Mütze, Skanderbeg-Emblem, Ordenskette & Bruststernen).
  * **Viktoria Luise** (`GER`) — im preußischen Husaren-Ornat mit Diadem.
* **Deutsches Kaiserreich Remaster (`GER`):** Wilhelm II., Kronprinz Wilhelm III., Wilhelm IV. & August von Mackensen.
* **Hauptmächte 1936 Remaster:** Benito Mussolini + Imperator Mussolini, Viktor Emanuel III., Stanley Baldwin, Neville Chamberlain, Winston Churchill, Pierre Laval, Édouard Daladier, Franklin D. Roosevelt, Josef Stalin, Konrad Adenauer.
* **Bewusst unberührt:** **Kaiser Hirohito** (`JAP`, bleibt Vanilla) und **`GER_adolf_hitler`** (kompatibel mit externen Portrait-Packs wie *Alternative Portrait*).

### 2. UI & QoL-Overhaul (`mod/interface/`, abgeleitet aus `v1.20.1.0`)
* **Snappy Menüs:** Verkürzt `animation_time` der 15 wichtigsten Landes- und Divisionsfenster (`countryconstructionsview.gui`, `countryproductionlineview.gui`, `divisiondesignerview.gui` usw.) von `300 ms` auf `90 ms`.
* **Flüssigeres Scrollen:** Hebt `scroll_wheel_factor` (bei Werten `< 65`) auf `65` für deutlich schnelleres Scrollen in langen Bau- und Produktionslisten.

### 3. Karten-Optik & FPS-Boost (`mod/gfx/FX/`, `mod/map/terrain/*.dds`)
* **Karten- & Grenz-Tweaks (`constants.fxh`):** Reduzierter Distanz-Nebel (`FOG_MAX = 0.14f`), klarere Landesgrenzen beim Herauszoomen (`GB_OPACITY_FAR = 0.95f`), bei Nacht und unter Nebel des Krieges.
* **Ruhigeres & schnelleres Wasser (`pdxwater.shader`):** 1-Tap-Heightmap-Sampling in `MultiSampleTexX` für höhere FPS auf Ozeanen sowie gedämpfte Blendung/Refraktion.
* **Crisp Borders (`border_country_0..2.dds`, `border_province_0..2.dds`):** Kontrastreichere, schärfere Grenz-Texturen ohne `.bmp`-Modifikation.

### 4. Farbcodierte Toolbar & Deutsche Warn-Tooltips
* **11 farbcodierte Topbar-Buttons (`mod/gfx/interface/topbar/toolbar/`):** Dezente metallische Farbakzente für Entscheidungen, Geheimdienst, Forschung, Diplomatie, Handel, Markt, Bauwesen, Produktion, Rekrutierung, Logistik & Stab.
* **Klare deutsche Alerts (`mod/localisation/german/replace/vpi_alerts_l_german.yml`):** UTF-8-BOM-sichere Hervorhebung kritischer Meldungen (Seeinvasionen, Luftüberlegenheit, Nachschub, freie Fabriken, untätige Forschung, Ressourcen, MIOs, ablaufende Entscheidungen).

---

## 📦 Installation (Standalone & als Concert-of-Powers-Extension)

### Option A: Per `git clone`
```bash
git clone https://github.com/Geronimo1106/concert-of-powers-ironman-hoi4.git concert_of_powers_ironclad
```
Erstelle anschließend eine `.mod`-Datei in deinem Paradox-Mod-Ordner:
* **Windows:** `%USERPROFILE%\Documents\Paradox Interactive\Hearts of Iron IV\mod\concert_of_powers_ironclad.mod`
* **Linux (Native):** `~/.local/share/Paradox Interactive/Hearts of Iron IV/mod/concert_of_powers_ironclad.mod`
* **Linux (Steam/Proton):** `~/.local/share/Steam/steamapps/compatdata/394360/pfx/drive_c/users/steamuser/Documents/Paradox Interactive/Hearts of Iron IV/mod/concert_of_powers_ironclad.mod`
* **macOS:** `~/Documents/Paradox Interactive/Hearts of Iron IV/mod/concert_of_powers_ironclad.mod`

Inhalt der `.mod`-Datei (Pfad anpassen):
```text
version="1.0.0"
tags={
	"Graphics"
	"Utilities"
	"Fixes"
}
name="Konzert der Mächte: Ironclad — Porträts, Karte & UI"
picture="thumbnail.png"
supported_version="1.20.*"
path="/DEIN/PFAD/ZU/concert_of_powers_ironclad/mod"
```

### Option B: Im Paradox Launcher aktivieren
1. **Standalone (Ironman / Achievements):** Nur **„Konzert der Mächte: Ironclad — Porträts, Karte & UI“** aktivieren und prüfen, dass der **grüne Achievement-Pokal** aktiv ist.
2. **Als Extension zu Concert of Powers:** Einfach zusätzlich zu [**Konzert der Mächte**](https://github.com/NotRin7/concert-of-powers-hoi4) im selben Playset aktivieren (`0` Dateikonflikte).

---

## 🇬🇧 English Summary (`Concert of Powers: Ironclad`)

**Concert of Powers: Ironclad (`v1.0.0`)** is a **100% Ironman- and Achievement-compatible** graphics, UI, shader, and portrait overhaul for *Hearts of Iron IV (v1.20.\*)* — built to work both **standalone** and as a zero-conflict **visual companion extension** for [NotRin7/concert-of-powers-hoi4](https://github.com/NotRin7/concert-of-powers-hoi4):
* **Zero Checksum Touch:** Strictly avoids `common/`, `events/`, `history/`, and `map/*.txt|*.map|*.bmp|*.csv`.
* **Portraits (`156×210` 32-bit uncompressed DDS):** Modern DLC-style portraits for *Victoria Louise* (`GER`) and *King Zog* (`ALB`), German Kaiserreich remasters, and 1936 major leaders (leaving *Emperor Hirohito* and *GER_adolf_hitler* untouched).
* **Snappy UI & Faster Map:** 90 ms drawer animations, boosted scroll speed, crisp borders, reduced haze, and 1-tap water shader optimization.
* **Color-Coded Topbar & German Alert Highlights:** Clean metallic tints on all 11 toolbar buttons and high-contrast German alert tooltips.

---

## 🛠️ Developer Build & CI Checks

To rebuild generated mod files from a local Vanilla HOI4 installation (override install path via `HOI4_ROOT` if needed):
```bash
HOI4_ROOT="/path/to/Hearts of Iron IV" python3 scripts/build_ui_tweaks.py
python3 scripts/build_crisp_borders.py
python3 scripts/build_colored_buttons.py
python3 scripts/build_portraits.py
```
To run full Ironman, Conflict, DDS, Localisation & GUI validation locally or in CI (no game install required):
```bash
python3 scripts/verify_ironman.py
HOI4_CI_NO_GAME=1 python3 scripts/verify_ironman.py
```

## License
Released under the [MIT License](LICENSE).
