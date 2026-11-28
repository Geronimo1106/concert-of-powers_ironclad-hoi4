# Concert of Powers – Ironman Overhaul (HOI4 v1.20.*)

Eine 100 % Ironman- und Achievement-kompatible Vanilla+ Mod für **Hearts of Iron IV** (`Operation Postern v1.20.*`), optimiert für **2560×1440**, deutsche Spielsprache (`l_german`) und konfliktfreien Betrieb mit dem `Immersive`-Playset.

## Features

- **UI & QoL (`mod/interface/`):** Schnellere Menü-Animationen (`animation_time = 90`), höherer Scroll-Faktor (`scroll_wheel_factor = 65`) und `smooth_scrolling = yes` in 15 zentralen Landes- und Divisionsfenstern.
- **Karten-Optik & FPS-Boost (`mod/gfx/FX/`, `mod/map/terrain/`):** Reduzierter Distanz-Nebel (`FOG_MAX`), klarere Landes-/Provinzgrenzen bei Nacht, FOW und Zoom-Out sowie 1-Tap-Wasser-Heightmap-Sampling und gedämpfte Wasser-Blendung.
- **Farbcodierte Toolbar-Buttons (`mod/gfx/interface/topbar/toolbar/`):** Alle 11 Topbar-Toolbar-Buttons (`110×41`, 2 Frames) mit abgestimmten Farbakzenten.
- **Deutsche Warn-Tooltips (`mod/localisation/german/replace/vpi_alerts_l_german.yml`):** Farblich hervorgehobene Alerts (Seeinvasionen, Luftüberlegenheit, Nachschub, freie Fabriken, Forschung, Ressourcen, MIOs, ablaufende Entscheidungen).
- **Porträts (`mod/gfx/leaders/`):** 17 Anführer-Porträts (`156×210`, unkomprimierte 32-Bit-DDS), darunter das Deutsche Kaiserreich (`Wilhelm II.`, `Wilhelm III.`, `Wilhelm IV.`, `August von Mackensen`, `Viktoria Luise` im Hirohito-DLC-Stil), `König Zog I.` (`ALB`, Original-Pose im Hirohito-DLC-Stil) sowie remasterte Hauptmächte 1936. **Kaiser Hirohito** (`JAP`) und **`GER_adolf_hitler`** bleiben bewusst unberührt (Vanilla bzw. externes Portrait-Pack).

## Struktur

```text
├── assets/portraits_raw/   # Custom PNG/JPG-Quellen (z. B. GER_victoria.jpg, ALB_king_zog.jpg)
├── mod/                    # Reiner, vom Spiel geladener Mod-Ordner
└── scripts/                # Reproduzierbare Build- & Ironman-Prüfskripte
```

## Build- & Prüfskripte (`scripts/`)

Alle Skripte nutzen standardmäßig `/home/gero/Games/Steam/steamapps/common/Hearts of Iron IV`, lassen sich aber per Umgebungsvariable `HOI4_ROOT` auf jeden beliebigen Installationspfad umleiten:

```bash
HOI4_ROOT="/pfad/zu/Hearts of Iron IV" python3 scripts/verify_ironman.py
```

- `scripts/build_ui_tweaks.py` – Erzeugt die `.gui`-Tweaks aus den Vanilla-1.20-Dateien.
- `scripts/build_crisp_borders.py` – Erzeugt geschärfte Grenz-`.dds`-Texturen aus Vanilla.
- `scripts/build_colored_buttons.py` – Färbt die 11 Vanilla-Toolbar-Buttons ein.
- `scripts/build_portraits.py` – Konvertiert Custom-Quellen aus `assets/portraits_raw/` bzw. remastert Vanilla-Porträts in `156×210`-DDS und baut `mod/thumbnail.png`.
- `scripts/verify_ironman.py` – Prüft Checksum-Kompatibilität gegen `checksum_manifest.txt`, Playset-Konflikte, DDS-Formate, UTF-8-BOM-Localisation, GUI-Syntax und Descriptoren.

## Aktivierung im Paradox Launcher

1. Lokalen Descriptor `~/.local/share/Paradox Interactive/Hearts of Iron IV/mod/hoi4_vanilla_plus_ironman.mod` auf `path="<pfad-zum-repo>/mod"` setzen.
2. Im Paradox Launcher die Mod **Vanilla+ Ironman Overhaul** im gewünschten Playset (z. B. **Immersive**) aktivieren.
3. Beim Spielstart prüfen, dass neben Ironman der **grüne Pokal** für Achievements aktiv ist.
