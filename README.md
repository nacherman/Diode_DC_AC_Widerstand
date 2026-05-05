# Rechner: Gleich- und Wechselstromwiderstand einer Diode

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![GUI](https://img.shields.io/badge/GUI-Tkinter-FFD43B?logo=python&logoColor=black)](https://docs.python.org/3/library/tkinter.html)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc/4.0/)
[![Status](https://img.shields.io/badge/Status-stabil-brightgreen)]()
[![Plattform](https://img.shields.io/badge/Plattform-Windows%20%7C%20Linux%20%7C%20macOS-blue)]()

Inhaltsverzeichnis: [Features](#features) - [Schaltung](#schaltung) - [Mathematische Grundlagen](#mathematische-grundlagen) - [Ordnerstruktur](#ordnerstruktur) - [Installation](#installation) - [Verwendung](#verwendung) - [Lizenz](#lizenz)

> Tkinter-Rechner zur Bestimmung des **Gleichstromwiderstands `R_F`** und des **differentiellen Wechselstromwiderstands `r_D`** einer Halbleiterdiode am gewaehlten Arbeitspunkt - mit nachvollziehbarem Loesungsweg in deutscher Sprache.

---

## Features

- Zwei waehlbare Berechnungsmodi:
  - **Gleichstromwiderstand** `R_F = U_F / I_F`
  - **Wechselstromwiderstand (differentiell)** `r_D = ΔU_F / ΔI_F`
- Beliebige Groesse als Unbekannte berechenbar (z. B. `R_F`, `U_F`, `I_F` bzw. `r_D`, `ΔU_F`, `ΔI_F`).
- Einheitenwahl per Dropdown: `kΩ` / `Ω` / `mΩ`, `kV` / `V` / `mV` / `µV`, `A` / `mA` / `µA`.
- Automatische Umrechnung in Basiseinheiten (V, Ω, A) vor der Berechnung.
- Konfigurierbare Anzahl signifikanter Anzeigestellen (Standard: 4).
- Schaltflaeche **"Erklaeren"** mit ausfuehrlichem, schrittweisem Loesungsweg.
- Schaltflaeche **"Beispiel"** mit vorgegebenen, plausiblen Beispielwerten.
- Hochpraezise Arithmetik ueber `decimal` (30 Dezimalstellen interne Genauigkeit).
- Robustes Fehlerhandling (fehlende Eingaben, ungueltige Zahlen, Division durch Null).

---

## Schaltung

Modelliert wird der typische Diodenarbeitspunkt: eine DC-Vorspannung `U_B` treibt ueber den Vorwiderstand `R_V` einen Strom `I_D` durch die Diode `D`. Eine kleine ueberlagerte Wechselspannung `u_S` liefert die Auslenkungen `ΔU_F` / `ΔI_F`, aus denen sich der differentielle Widerstand `r_D` ergibt.

![Schaltbild Diode DC/AC Widerstand](docs/circuit.png)

Das Schaltbild wird mit [`schemdraw`](https://schemdraw.readthedocs.io/) reproduzierbar erzeugt:

```bash
python docs/generate_circuit.py
```

---

## Mathematische Grundlagen

**Shockley-Gleichung** (Diodenkennlinie):

```math
I_D \;=\; I_S \left( e^{\,U_D / (n\,U_T)} - 1 \right)
```

mit Saettigungsstrom `I_S`, Emissionskoeffizient `n` (typ. 1 ... 2) und Temperaturspannung `U_T = k_B T / q ≈ 25,85 mV` bei `T = 300 K`.

**Gleichstromwiderstand am Arbeitspunkt** (statisch, "DC"):

```math
R_F \;=\; \frac{U_F}{I_F}
```

**Differentieller Wechselstromwiderstand** (Kleinsignal, "AC"):

```math
r_D \;=\; \left.\frac{\partial U_D}{\partial I_D}\right|_{AP}
       \;=\; \frac{\Delta U_F}{\Delta I_F}
       \;\approx\; \frac{n\,U_T}{I_D}
```

> Der Rechner verwendet die direkten, messbaren Definitionen `R_F = U_F / I_F` und `r_D = ΔU_F / ΔI_F` und ist damit unabhaengig von Diodenparametern wie `I_S` oder `n`.

---

## Ordnerstruktur

```text
Diode_DC_AC_Widerstand/
├── diode_dc_ac_widerstand.py   # Hauptprogramm (Tkinter-GUI)
├── requirements.txt            # Optionale Abhaengigkeiten (Build / Diagramm)
├── README.md                   # Diese Datei
└── docs/
    ├── circuit.png             # Schaltbild (PNG, fuer README)
    ├── circuit.svg             # Schaltbild (SVG, skalierbar)
    └── generate_circuit.py     # Skript zur Reproduktion des Schaltbilds
```

---

## Installation

Voraussetzungen: **Python 3.10 oder neuer** mit Tkinter (unter Windows/macOS bereits enthalten; unter Linux ggf. `sudo apt install python3-tk`).

```bash
# Repository klonen oder Ordner kopieren
cd Diode_DC_AC_Widerstand

# Virtuelle Umgebung anlegen
python -m venv .venv

# Aktivieren - Windows (PowerShell)
.venv\Scripts\Activate.ps1
# Aktivieren - Linux / macOS
source .venv/bin/activate

# Optionale Abhaengigkeiten installieren
# (nur noetig fuer EXE-Build und/oder Schaltbild-Erzeugung)
pip install -r requirements.txt
```

> Hinweis: Der reine Programmstart benoetigt **keine** zusaetzlichen Pakete - es genuegt ein Python mit Tkinter. `requirements.txt` deckt nur optionale Workflows (PyInstaller, schemdraw) ab.

---

## Verwendung

### Programm starten

```bash
python diode_dc_ac_widerstand.py
```

1. Modus waehlen: **Gleichstromwiderstand R_F** oder **Wechselstromwiderstand r_D**.
2. Die zu berechnende Groesse markieren (das zugehoerige Eingabefeld wird gesperrt).
3. Bekannte Werte eingeben und passende Einheiten waehlen.
4. Auf **Berechnen** klicken - das Ergebnis erscheint im Feld der gesuchten Groesse.
5. Mit **Erklaeren** den vollstaendigen Loesungsweg in einem zweiten Fenster anzeigen.
6. Mit **Beispiel** einen vorbereiteten Demo-Datensatz laden.

### Eigenstaendige Windows-EXE bauen (optional)

Mit [PyInstaller](https://pyinstaller.org/) laesst sich eine portable `.exe` ohne Python-Installation erzeugen:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "Diode_DC_AC_Widerstand" diode_dc_ac_widerstand.py
```

Das fertige Programm liegt anschliessend unter `dist/Diode_DC_AC_Widerstand.exe`.

---

## Lizenz

Dieses Projekt steht unter der **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)** Lizenz.
Sie duerfen das Material teilen und bearbeiten, jedoch **nicht fuer kommerzielle Zwecke**, und muessen angemessene Urheber- und Rechteangaben machen.

Volltext: <https://creativecommons.org/licenses/by-nc/4.0/deed.de>

---

## Danksagung

- Schaltbilderstellung mit [schemdraw](https://schemdraw.readthedocs.io/) von Collin Delker.
- GUI mit dem in der Python-Standardbibliothek enthaltenen [Tkinter](https://docs.python.org/3/library/tkinter.html).
- Hochgenaue Arithmetik ueber das [`decimal`](https://docs.python.org/3/library/decimal.html)-Modul.
