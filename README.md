# Konzert der Mächte: Ironclad — Porträts, Karte & UI (HOI4 v1.20.*)
### Concert of Powers: Ironclad — Standalone Ironman Visuals & Companion Extension

> **100 % Ironman- & Achievement-kompatibel (`v1.0.0`)** — funktioniert sowohl **eigenständig (Standalone)** für Achievements als auch ohne jede Dateikollision als **Visual-Extension** für [**Konzert der Mächte (Concert of Powers)**](https://github.com/NotRin7/concert-of-powers-hoi4)!
> Berührt **keine** Dateien aus `checksum_manifest.txt` (`common/`, `events/`, `history/`, `map/*.txt|*.map|*.bmp|*.csv`).

---

## 🇩🇪 Überblick & Alle Features

### 1. Maximales UI- & QoL-Overhaul (`mod/interface/`, `34` `.gui`-Dateien aus `v1.20.1.0`)
* **Snappy Menüs (`90 ms`):** Verkürzt `animation_time` in allen `34` wichtigen Landes-, Militär-, Designer-, Fokusbaum-, Friedenskonferenz-, Schlachtplan- und Einheitenfenstern (`alerts.gui` bleibt für volle CoP-Kompatibilität unangetastet).
* **Flüssigeres Scrollen:** Hebt `scroll_wheel_factor` (bei Werten `< 65`) auf `65` für schnelles Scrollen in langen Bau-, Produktions-, Vorlagen- und Designer-Listen.

### 2. Alle 18 Kartengrenzen, Shader & Late-Game-FPS (`mod/gfx/FX/`, `mod/map/terrain/*.dds`)
* **18 geschärfte Grenz-Texturen:** Landes-, Provinz-, Staats-, See-, Seezonen-Grenzen sowie **karmesinrot hervorgehobene unpassierbare Grenzen** (`border_impassable_0..2.dds` für Alpen/Sahara/Himalaya).
* **Karten-Klarheit & Late-Game-FPS (`constants.fxh`, `pdxwater.shader`):** Sattere politische Farben (`COLORMAP_OVERLAY_STRENGTH = 0.84f`), reduzierter Distanz-Nebel (`FOG_MAX = 0.14f`) & Winter-Schleier (`SNOW_OPACITY_MAX = 0.10f`), klarere Grenzen bei Nacht/FOW/Zoom-Out, frühere Partikel-Ausblendung (`PARTICLE_FADE_STOP_DISTANCE = 220`), stärkere Stadtlichter & Schlachtplan-Blinkpfeile sowie 1-Tap-Wasser-Heightmap-Sampling und gedämpfte Wasser-Blendung.

### 3. Farbcodierte Topbar, Speed-Bar & UI-Icons (`mod/gfx/interface/`)
* **11 farbcodierte Toolbar-Buttons (`110×41`):** Dezente metallische Farbakzente für alle Hauptmenü-Buttons.
* **Heer / Marine / Luftwaffe Overview-Buttons (`76×38`):** Farblich abgestimmt (Olivgrün / Marineblau / Cyan).
* **Speed-Bar (`speed_step.dds`) & Crisp Icon Strips:** Leuchtend ablesbare Geschwindigkeitsstufen sowie kontrast- und farbverstärkte `building_icon_strip.dds` & `resources_strip.dds`.

### 4. Maximale Deutsche Tooltips & Audio-QoL (`mod/localisation/german/replace/`, `mod/sound/menu/`)
* **3 UTF-8-BOM-Localisations:**
  * `vpi_alerts_l_german.yml` — farbcodierte kritische Meldungen (Seeinvasionen, Luftüberlegenheit, Nachschub, freie Fabriken, Forschung, Ressourcen, MIOs).
  * `vpi_terrain_l_german.yml` — farbcodierte Geländetypen (`Ebene` grün, `Wald/Hügel` gelb, `Stadt/Sumpf/Dschungel` orange, `Gebirge/Wüste` rot) sowie Gefechtsbreiten- & Bewegungskosten-Werte.
  * `vpi_economy_l_german.yml` — hervorgehobene Produktions-Effizienz-, Baugeschwindigkeits- & Reparatur-Hinweise.
* **Kritische Alert-Sounds (`4` `.wav`-Dateien):** `high_alert_01.wav` (Seeinvasion), `naval_alert_01.wav`, `supply_alert_01.wav` und `alert_air_01.wav` sauber präsenzbetont und normalisiert ohne Übersteuern.

### 5. Porträts (`mod/gfx/leaders/`, `156×210` Uncompressed 32-Bit DDS)
* **Neue DLC-Stil-Porträts (Hirohito-DLC-Look):** **König Zog I.** (`ALB`) & **Viktoria Luise** (`GER`).
* **Deutsches Kaiserreich Remaster (`GER`):** Wilhelm II., Kronprinz Wilhelm III., Wilhelm IV. & August von Mackensen.
* **Hauptmächte 1936 Remaster:** Benito Mussolini + Imperator Mussolini, Viktor Emanuel III., Stanley Baldwin, Neville Chamberlain, Winston Churchill, Pierre Laval, Édouard Daladier, Franklin D. Roosevelt, Josef Stalin, Konrad Adenauer.
* **Bewusst unberührt:** **Kaiser Hirohito** (`JAP`, bleibt Vanilla) und **`GER_adolf_hitler`** (kompatibel mit externen Portrait-Packs wie *Alternative Portrait*).

---

## 📦 Installation (Standalone & als Concert-of-Powers-Extension)

### Option A: Per `git clone`
```bash
git clone https://github.com/Geronimo1106/concert-of-powers_ironclad-hoi4.git concert_of_powers_ironclad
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

**Concert of Powers: Ironclad (`v1.0.0`)** is a **100% Ironman- and Achievement-compatible** graphics, UI, shader, audio, and portrait overhaul for *Hearts of Iron IV (v1.20.\*)* — built to work both **standalone** and as a zero-conflict **visual companion extension** for [NotRin7/concert-of-powers-hoi4](https://github.com/NotRin7/concert-of-powers-hoi4):
* **Zero Checksum Touch:** Strictly avoids `common/`, `events/`, `history/`, and `map/*.txt|*.map|*.bmp|*.csv`.
* **Maximum UI & Clarity:** `34` snappy `90 ms` GUIs with `65` scroll factor, all `18` crisp borders (incl. crimson impassable borders), late-game particle/water FPS shaders, colored toolbar + Army/Navy/Air overview buttons, enhanced speed bar, crisp building/resource icon strips, color-coded terrain/economy/alert tooltips, and clearer critical alert WAVs.
* **Portraits (`156×210` 32-bit uncompressed DDS):** Modern DLC-style portraits for *Victoria Louise* (`GER`) and *King Zog* (`ALB`), German Kaiserreich remasters, and 1936 major leaders (leaving *Emperor Hirohito* and *GER_adolf_hitler* untouched).

---

## 🛠️ Developer Build & CI Checks

To rebuild every generated mod file from a local Vanilla HOI4 installation (override install path via `HOI4_ROOT` if needed):
```bash
HOI4_ROOT="/path/to/Hearts of Iron IV" python3 scripts/build_all.py
```
To run full Ironman, Conflict, DDS, Localisation, Audio & GUI validation locally or in CI (no game install required):
```bash
python3 scripts/verify_ironman.py
HOI4_CI_NO_GAME=1 python3 scripts/verify_ironman.py
```

## License
Released under the [MIT License](LICENSE).
