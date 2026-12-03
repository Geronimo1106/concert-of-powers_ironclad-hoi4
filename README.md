# Konzert der Mächte: Ironclad — Porträts, Karte & UI (HOI4 v1.20.*)
### Concert of Powers: Ironclad — Standalone Ironman Visuals & Companion Extension

![HOI4 Version](https://img.shields.io/badge/HOI4-v1.20.*-blue?style=flat-square)
![Ironman & Achievements](https://img.shields.io/badge/Ironman%20%26%20Achievements-100%25%20Kompatibel-brightgreen?style=flat-square)
![Concert of Powers Extension](https://img.shields.io/badge/Concert%20of%20Powers-v3.1.0%20Kompatibel-gold?style=flat-square)
[![Validate Ironman Mod](https://github.com/Geronimo1106/concert-of-powers_ironclad-hoi4/actions/workflows/validate.yml/badge.svg)](https://github.com/Geronimo1106/concert-of-powers_ironclad-hoi4/actions/workflows/validate.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square)

> **Zwei getrennte Releases (`v1.1.0`):**
> * **Release 1 — Ironman Standalone (`Ironclad_Ironman_Standalone.zip`):** 100 % reines Ironman-/Achievement-Paket **ohne** jegliche Zusatzdateien für andere Mods (`common/`, `events/`, `history/`, `map/*.txt|*.map|*.bmp|*.csv` sowie alle CoP-Dateien bleiben komplett außen vor).
> * **Release 2 — Concert of Powers Extension (`Ironclad_CoP_Extension.zip`):** Enthält das komplette Ironman-Paket **plus** den abgestimmten Overlay für [**Konzert der Mächte (Concert of Powers v3.1.0 @ `c690aac`)**](https://github.com/NotRin7/concert-of-powers-hoi4) (`cop_topbar_chancellery.dds` im Imperial-Teal-Stil & `dependencies`-Ladereihenfolge).

---

## ✨ Feature-Matrix (Überblick)

| Kategorie | Highlights | Umfang | Checksum |
| :--- | :--- | :--- | :---: |
| **🖥️ UI & QoL** | `90 ms` Menü-Animationen, `65`er Scroll-Faktor (`1440p`-ready) | `34` `.gui`-Dateien | ✅ Unverändert |
| **🗺️ Karte & FPS** | 1-Tap-Wasser-Shader, weniger Nebel/Schnee-Haze, Partikel-Culling, 18 Borders + rote unpassierbare Grenzen | `18` `.dds` + `2` Shader | ✅ Unverändert |
| **🎨 Topbar & Icons** | Farbcodierte Toolbar- & Armee/Marine/Luft-Buttons, klare Speed-Bar, schärfere Strips *(+ CoP-Staatskanzlei im CoP-Release)* | `17` `.dds` *(`+1` CoP)* | ✅ Unverändert |
| **🇩🇪 Tooltips** | Farbcodierte Alerts, Geländetypen & Gefechtsbreiten, Produktions-/Bau-Werte (UTF-8 BOM) | `3` `.yml`-Dateien | ✅ Unverändert |
| **🔊 Audio-QoL** | Präsenzbetonte & normalisierte kritische Warn-Sounds (Seeinvasion, Marine, Nachschub, Luft) | `4` `.wav`-Dateien | ✅ Unverändert |
| **🖼️ Porträts** | Neue Hirohito-DLC-Stil Porträts (`Viktoria Luise`, `König Zog I.` – ideal auch für CoPs neuen Albanien-Fokusbaum!), Deutsches Kaiserreich & Hauptmächte 1936 | `17` `.dds` (`156×210`) | ✅ Unverändert |
| **🛡️ CI & Verify** | Automatische Checksum-, Purity-, Playset-, CoP-Core-Schutz-, DDS-, WAV-, YML- & GUI-Prüfung | `verify_ironman.py` | ✅ Automatisiert |

---

## 🇩🇪 Detaillierte Feature-Liste

### 1. UI & QoL-Overhaul (`mod/interface/`, abgeleitet aus `v1.20.1.0`)
* **Sofort reagierende Menüs:** `animation_time` in allen `34` wichtigen Fenstern von `300 ms` auf `90 ms` verkürzt.
* **Schnelleres & flüssiges Scrollen:** `scroll_wheel_factor` (bei Werten `< 65`) auf `65` angehoben für lange Bau-, Produktions-, Vorlagen- und Designer-Listen.
* **Volle CoP-Kompatibilität:** `alerts.gui`, `frontendmainview.gui`, `zz_eu_diplomacy.gui`, `zz_eu_diplomacy.gfx` & `background_extended.dds` bleiben bewusst unberührt.

<details>
<summary><b>Alle 34 optimierten .gui-Fenster anzeigen</b></summary>

- [x] `airwingreorganization.gui` (Luftgeschwader)
- [x] `battleplantools.gui` (Schlachtplan-Werkzeuge)
- [x] `command_character_view.gui` (Kommandanten-Ansicht)
- [x] `countryarmyview.gui` (Armee-Übersicht)
- [x] `countryconstructionsview.gui` (Bauwesen)
- [x] `countrydecisionview.gui` (Entscheidungen)
- [x] `countrydeploymentview.gui` (Rekrutierung & Aufstellung)
- [x] `countrydiplomacyview.gui` (Diplomatie)
- [x] `countryintelligenceagencyview.gui` (Geheimdienst)
- [x] `countrylogisticsview.gui` (Logistik)
- [x] `countryoccupationview.gui` (Besatzung & Widerstand)
- [x] `countryofficercorpview.gui` (Offizierskorps)
- [x] `countrypoliticsview.gui` (Politik & Regierung)
- [x] `countryproductionlineview.gui` (Produktion)
- [x] `countrystateview.gui` (Staatsansicht)
- [x] `countrytechnologyview.gui` (Forschung)
- [x] `countrytradeview.gui` (Handel)
- [x] `detailedwindows.gui` (Detailfenster)
- [x] `divisiondesignerview.gui` (Divisions-Designer)
- [x] `equipmentdesignerview.gui` (Schiffs-/Ausrüstungs-Designer)
- [x] `equipmentoverview.gui` (Ausrüstungsübersicht)
- [x] `frontendgamesetupview.gui` (Spiel-Setup)
- [x] `menubar.gui` (Menü- & Kartenmodus-Leiste)
- [x] `nationalfocusview.gui` (Fokusbaum)
- [x] `naval_strategic_region_view.gui` (Marine-Seezonen)
- [x] `naviesview.gui` (Flottenübersicht)
- [x] `operationoverview.gui` (Geheimdienst-Operationen)
- [x] `peaceconferencewindow.gui` (Friedenskonferenz)
- [x] `plane_designer_view.gui` (Flugzeug-Designer)
- [x] `popupwindow.gui` (Popups)
- [x] `powerbalanceview.gui` (Machtgleichgewicht)
- [x] `strategicairview.gui` (Strategische Luftwaffe)
- [x] `tank_designer_view.gui` (Panzer-Designer)
- [x] `unitview.gui` (Einheitenansicht)

</details>

---

### 2. Alle 18 Kartengrenzen, Shader & Late-Game-FPS (`mod/gfx/FX/`, `mod/map/terrain/*.dds`)
* **Klarere Karte (`constants.fxh`):**
  * Sattere politische Farben (`COLORMAP_OVERLAY_STRENGTH = 0.84f`)
  * Reduzierter Distanz-Nebel (`FOG_MAX = 0.14f`) & weniger Winter-Schleier im Zoom-Out (`SNOW_OPACITY_MAX = 0.10f`)
  * Klarere Grenzen im Zoom-Out (`GB_OPACITY_FAR = 0.95f`), bei Nacht (`BORDER_NIGHT_DESATURATION_MAX = 0.12f`) & unter Nebel des Krieges (`BORDER_FOW_REMOVAL_FACTOR = 0.92f`)
  * Stärkere Nacht-Stadtlichter (`CITY_LIGHTS_INTENSITY = 6.5`) & deutlichere ausgewählte Schlachtplan-Pfeile (`MAP_ARROW_SEL_BLINK_RANGE = 0.85f`)
* **Late-Game-FPS (`pdxwater.shader`, `constants.fxh`):**
  * `MultiSampleTexX` im Wasser-Shader von 9-Tap auf 1-Tap vereinfacht + gedämpfte Reflektion/Blendung (`fresnelBias = 0.25f`, `vSpecularIntensity = 0.005f`)
  * Frühere Partikel-Ausblendung beim Rauszoomen (`PARTICLE_FADE_START_DISTANCE = 80`, `PARTICLE_FADE_STOP_DISTANCE = 220`)

<details>
<summary><b>Alle 18 geschärften Grenz-Texturen anzeigen</b></summary>

- [x] `border_country_0..2.dds` — Schärfere Landesgrenzen
- [x] `border_province_0..2.dds` — Klarere Provinzlinien
- [x] `border_state_0..2.dds` — Kontrastreichere Staatsgrenzen
- [x] `border_impassable_0..2.dds` — **Karmesinrot hervorgehobene unpassierbare Grenzen** (Alpen, Sahara, Himalaya)
- [x] `border_sea_0..2.dds` — Klarere Seeprovinz-Grenzen
- [x] `border_sea_region_0..2.dds` — Klarere Seezonen-Grenzen

</details>

---

### 3. Farbcodierte Topbar, Speed-Bar & UI-Icons (`mod/gfx/interface/` & `cop_extension/`)

<details>
<summary><b>Alle 17 Ironman-Grafiken (+1 CoP-Overlay) anzeigen</b></summary>

- [x] **11 farbcodierte Toolbar-Buttons (`110×41`, 2 Frames):** Entscheidungen (Gold), Geheimdienst (Violett), Forschung (Cyan), Diplomatie (Königsblau), Handel (Smaragd), Internationaler Markt (Kupfer), Bauwesen (Bernstein), Produktion (Stahlblau), Rekrutierung (Olivgrün), Logistik (Karminrot), Offizierskorps (Messing)
- [x] **3 Übersicht-Buttons (`76×38`):** `armyoverview_button.dds` (Olivgrün), `navyoverview_button.dds` (Marineblau), `airoverview_button.dds` (Cyan)
- [x] **Spielgeschwindigkeit (`84×10`):** `speed_step.dds` mit leuchtenderen aktiven (Smaragd) & Pause-Stufen (Karmin-Bernstein)
- [x] **Crisp Icon Strips:** `buildings/building_icon_strip.dds` (`1426×46`) & `resources_strip.dds` (`189×27`) mit +22 % Vibrance, Kontrast & Schärfe
- [x] **Nur im CoP-Extension-Release (`cop_extension/`):** `cop_topbar_chancellery.dds` (`110×41`, 2 Frames) im passenden **Imperial-Teal** (im reinen Ironman-Release **nicht** enthalten!)

</details>

---

### 4. Deutsche Warn- & Info-Tooltips + Audio-QoL (`mod/localisation/german/replace/`, `mod/sound/menu/`)
* **UTF-8-BOM-Localisations (update-sicher über `replace/`):**
  * [x] `vpi_alerts_l_german.yml` — farblich hervorgehobene Alerts (Seeinvasionen, Luftüberlegenheit, Nachschub, freie Fabriken, untätige Forschung, Ressourcen, MIOs, ablaufende Entscheidungen)
  * [x] `vpi_terrain_l_german.yml` — farbcodierte Geländetypen (`Ebene` grün, `Wald/Hügel` gelb, `Stadt/Sumpf/Dschungel` orange, `Gebirge/Wüste` rot) + hervorgehobene Gefechtsbreiten & Bewegungskosten
  * [x] `vpi_economy_l_german.yml` — hervorgehobene Produktions-Effizienz-, Baugeschwindigkeits- & Reparatur-Werte
* **Kritische Alarm-WAVs (`mod/sound/menu/`):**
  * [x] `high_alert_01.wav` (Seeinvasion), `naval_alert_01.wav`, `supply_alert_01.wav` & `alert_air_01.wav` sauber präsenzbetont und ohne Übersteuern normalisiert

---

### 5. Porträts (`mod/gfx/leaders/`, `156×210` Uncompressed 32-Bit DDS)

<details>
<summary><b>Alle 17 enthaltenen Anführer-Porträts anzeigen</b></summary>

- **Neuer Hirohito-DLC-Stil:**
  - [x] `ALB` **König Zog I.** (`Portrait_Albania_King_Zog.dds`)
  - [x] `GER` **Viktoria Luise** (`portrait_ger_victoria_louise.dds`)
- **Deutsches Kaiserreich Remaster (`GER`):**
  - [x] **Wilhelm II.** (`portrait_ger_wilhelm_ii.dds`)
  - [x] **Kronprinz Wilhelm III.** (`portrait_ger_wilhelm_iii.dds`)
  - [x] **Wilhelm IV.** (`portrait_GER_wilhelm_iv.dds`)
  - [x] **August von Mackensen** (`portrait_ger_august_von_mackensen.dds`)
- **Hauptmächte 1936 Remaster:**
  - [x] `ITA` **Benito Mussolini**, **Imperator Mussolini**, **König Viktor Emanuel III.**
  - [x] `ENG` **Stanley Baldwin**, **Neville Chamberlain**, **Winston Churchill**
  - [x] `FRA` **Pierre Laval**, **Édouard Daladier**
  - [x] `USA` **Franklin D. Roosevelt**
  - [x] `SOV` **Josef Stalin**
  - [x] `GER` **Konrad Adenauer**
- **Bewusst unberührt (Vanilla / externe Packs):**
  - **Kaiser Hirohito** (`JAP`) bleibt Vanilla
  - **`GER_adolf_hitler`** bleibt unangetastet (kompatibel mit *Alternative Portrait*)

</details>

---

## 🗺️ Roadmap (Geplante Erweiterungen)
- [ ] Weitere Major- & Nebenmächte-Porträts im hellen Hirohito-DLC-Stil mit alternativen, markanteren Posen (aufbauend auf echten Vorlagen in `assets/portraits_raw/`)
- [ ] Optionale Custom-Keybinds (`mod/keybinds/`) für noch schnelleren Zugriff im Gefecht & Bauwesen

---

## 📦 Installation (2 getrennte Releases)

### Option A: Direkt als ZIP aus GitHub Releases (Empfohlen)
Wähle unter [**Releases**](https://github.com/Geronimo1106/concert-of-powers_ironclad-hoi4/releases) das passende Archiv:
1. **`Ironclad_Ironman_Standalone.zip` (`v1.1.0-ironman`)** — 100 % reines Ironman-/Achievement-Paket **ohne** CoP-Zusatzdateien.
2. **`Ironclad_CoP_Extension.zip` (`v1.1.0-cop`)** — Komplettpaket inkl. CoP-v3.1.0-Overlay (`cop_topbar_chancellery.dds` & `dependencies` für *Konzert der Mächte*).

Entpacke den enthaltenen Ordner (`ironclad_ironman` bzw. `ironclad_cop_extension`) in deinen Paradox-Mod-Ordner und lege dort die passende `.mod`-Datei an (auf Basis der enthaltenen `descriptor.mod` + `path="..."`):
* **Windows:** `%USERPROFILE%\Documents\Paradox Interactive\Hearts of Iron IV\mod\`
* **Linux (Native):** `~/.local/share/Paradox Interactive/Hearts of Iron IV/mod/`
* **Linux (Steam/Proton):** `~/.local/share/Steam/steamapps/compatdata/394360/pfx/drive_c/users/steamuser/Documents/Paradox Interactive/Hearts of Iron IV/mod/`
* **macOS:** `~/Documents/Paradox Interactive/Hearts of Iron IV/mod/`

### Option B: Per `git clone`
```bash
git clone https://github.com/Geronimo1106/concert-of-powers_ironclad-hoi4.git concert_of_powers_ironclad
```
Für die reine Ironman-Variante verweist deine `.mod`-Datei auf `.../concert_of_powers_ironclad/mod`; beide fertigen Release-ZIPs lassen sich zudem jederzeit lokal bauen über:
```bash
python3 scripts/package_releases.py
```

---

## 🇬🇧 English Summary (`Concert of Powers: Ironclad`)

**Concert of Powers: Ironclad (`v1.1.0`)** ships as **two clean separate releases** for *Hearts of Iron IV (v1.20.\*)*:
* **Release 1 — Ironman Standalone (`Ironclad_Ironman_Standalone.zip`):** 100% pure Ironman & Achievement overhaul with **zero** third-party/CoP-only files (`mod/` only; strictly avoids `common/`, `events/`, `history/`, and `map/*.txt|*.map|*.bmp|*.csv`).
* **Release 2 — Concert of Powers Extension (`Ironclad_CoP_Extension.zip`):** Everything from Ironman Standalone *plus* the [NotRin7/concert-of-powers-hoi4](https://github.com/NotRin7/concert-of-powers-hoi4) (`v3.1.0` @ `c690aac`) visual overlay (`cop_topbar_chancellery.dds` imperial-teal reskin and `dependencies` load order).
* **Included Tweaks:** `34` snappy `90 ms` GUIs (`65` scroll factor), all `18` crisp borders (incl. crimson impassable borders), late-game particle/water FPS shaders, colored toolbar + Army/Navy/Air overview buttons, enhanced speed bar, crisp building/resource icon strips, color-coded terrain/economy/alert tooltips, clearer critical alert WAVs, and `17` portraits (`156×210` 32-bit DDS, incl. *Victoria Louise* & *King Zog* in modern DLC style, leaving *Emperor Hirohito* and *GER_adolf_hitler* untouched).

---

## 🛠️ Developer Build & CI Checks

To rebuild every generated mod file from a local Vanilla HOI4 installation (override install path via `HOI4_ROOT` if needed):
```bash
HOI4_ROOT="/path/to/Hearts of Iron IV" python3 scripts/build_all.py
```
To run full Ironman, Purity, CoP-Core, Conflict, DDS, Localisation, Audio & GUI validation plus build both ZIPs in `dist/`:
```bash
python3 scripts/verify_ironman.py
HOI4_CI_NO_GAME=1 python3 scripts/verify_ironman.py
python3 scripts/package_releases.py
```

## License
Released under the [MIT License](LICENSE).
