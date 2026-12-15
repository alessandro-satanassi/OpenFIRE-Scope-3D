# OpenFIRE-Scope-3D

**[🇬🇧 English](#-english)** | **[🇮🇹 Italiano](#-italiano)** | **[🌐 OpenFIRE ESP32 Hub](https://alessandro-satanassi.github.io/OpenFIRE-ESP32)** | **[⚡ Firmware ESP32](https://github.com/alessandro-satanassi/OpenFIRE-Firmware-ESP32)** | **[🖥️ Scope Daemon](https://github.com/alessandro-satanassi/OpenFIRE-Scope-Daemon)**

<p align="center">
  <img src="images/scope_360_turntable.gif" alt="OpenFIRE-Scope-3D 360° Real Printed Turntable" width="760"><br>
  <em>📸 <strong>Real 3D-printed &amp; assembled prototype</strong> — 360° animation created from real photographs (not a 3D render).<br>
  📸 <strong>Prototipo reale stampato in 3D e assemblato</strong> — animazione 360° tratta da foto reali (non un render 3D).</em>
</p>

---

## 🇬🇧 English

**3D-printable LPVO tactical wireless sniper scope enclosure** designed for **OpenFIRE lightguns** — built around a **1.28" round IPS display (GC9A01)**, a **Waveshare ESP32-C5-Zero (Wi-Fi 6 / 5 GHz)**, an integrated **MIL-STD-1913 Picatinny double-wedge mount**, and a **glue-free mechanical assembly**.

### Highlights

- **Authentic LPVO Tactical Silhouette (`163.5 mm` overall length)** — Sleek hooded front objective bell (`Ø36 / Ø38 mm` AO ring), CNC-chamfered central billet, sculpted sniper ocular flare with knurled Nightforce-PTL style 45° throw lever, and optional snap-in accent color rings.
- **100% Hollow Front Objective Bore (`Ø24.8 mm`)** — Unobstructed front chamber right in front of the ESP32-C5 ceramic 5 GHz antenna for clean Wi-Fi 6 signal propagation and passive cooling.
- **True MIL-STD-1913 Picatinny Double-Wedge Clamp** — Compact `39 mm` mount (`30.0 mm` = exact 3-slot Picatinny pitch) secured by `2× M3×25` bolts passing straight through the rail cross-slots (acting as twin steel recoil lugs) into captive `M3` hex nuts, with symmetrical tactical collars on both flanks.
- **Glue-Free Precision Internals**:
  - **GC9A01 slide-in chamber** sized for factory-soldered straight 7-pin male headers.
  - **Anti-rotation ESP32-C5-Zero cradle (`09`)** modeled on official Waveshare `28.00 × 18.00 mm` specs — grips only the bottom corners and the `1.4 mm` protruding USB-C metal tip, keeping **all 18 pins (9+9), `BOOT`/`RST` buttons, LED, and RF module 100% clear** while centering the USB-C port directly under the removable top turret cap (`03`).
  - **Drop-in power switch bay (`SS12D00G3`)** mechanically locked on all 6 axes by an integrated L-cap and seamless 45° CNC apron on the front bell (`02`), blending flush with `01`'s buttress cheeks into one monolithic block.
  - **Flat-bottom bayonet retainer (`12`)** locking the 4-pin magnetic pogo-pin dock connector against spring lift.
  - **Optional rear optical lens seat (`Ø34.0 mm`)** retained by the knurled diopter ring (`04`).
- **Native FreeCAD Assembly Included** — Open [`cad/OpenFIRE_Scope.FCStd`](cad/OpenFIRE_Scope.FCStd) directly in **FreeCAD 1.0+ / 26.3** (includes all 12 printable parts + 4 reference hardware solids for easy remixing).

### 3D Exploded Assembly (12 Printable Parts + 4 Electronic Components)

<p align="center">
  <img src="images/scope_exploded_3d.gif" alt="OpenFIRE-Scope-3D Exploded Assembly Animation" width="760">
</p>

### Gallery (Real 3D-Printed Prototype & CAD Technical Views)

> 📸 **Real Photos:** Both the 360° animation at the top and the 4 photos below are captured from **real photographs** of an actual 3D-printed and assembled prototype (PLA Matte Black + Neon Green accent rings), isolated onto a dark studio backdrop.

| Front-Left 3/4 *(Real 3D Print — PLA Matte Black + Neon Green)* | Front-Right 3/4 *(Symmetrical Collars & Captive Nuts)* |
| :---: | :---: |
| ![Real Printed Front-Left 3/4](images/photo_front_left.jpg) | ![Real Printed Front-Right 3/4](images/photo_front_right.jpg) |

| Rear Ocular & Nightforce-Style Throw Lever | Side Profile (`163.5 mm` LPVO Silhouette) |
| :---: | :---: |
| ![Real Printed Rear Ocular](images/photo_ocular_rear.jpg) | ![Real Printed Side Profile](images/photo_side_left.jpg) |

| 3D Exploded Technical View *(HD Reference)* | Internal Cross-Section *(Electronics & Mechanical Locks)* |
| :---: | :---: |
| ![3D Exploded View](images/exploded_view_3d.png) | ![Internal Cutaway](images/internal_cutaway.png) |

<p align="center">
  <img src="images/build_plate_layout.png" alt="Optimized 12-Part Build Plate (250 × 250 mm)" width="760"><br>
  <em>Optimized 12-Part Build Plate (<code>250 × 250 mm</code>) — Pre-oriented in <code>3mf/OpenFIRE_Scope_Complete_Plate.3mf</code></em>
</p>

<details>
<summary>📐 View Studio CAD Renders (FreeCAD Reference Previews)</summary>

| CAD Left 3/4 | CAD Right 3/4 |
| :---: | :---: |
| ![CAD Left 3/4 View](images/hero_3d_left.png) | ![CAD Right 3/4 View](images/hero_3d_right.png) |

| CAD Rear Ocular | CAD Side Profile |
| :---: | :---: |
| ![CAD Ocular View](images/ocular_rear_3d.png) | ![CAD Side Profile](images/side_profile.png) |

</details>

### Repository Structure

```text
OpenFIRE-Scope-3D/
├── 3mf/                         # Ready-to-slice build plates (250×250 mm, pre-oriented)
│   ├── OpenFIRE_Scope_Complete_Plate.3mf   # All 12 parts (scope + accent rings + 6 cm test rail)
│   ├── OpenFIRE_Scope_Main_Plate.3mf       # 10 parts (scope + 6 cm test rail, no accent rings)
│   └── OpenFIRE_Scope_Accent_Rings.3mf     # 2 elastic snap-in accent rings (separate color)
├── stl/                         # Individual manifold printable STL files (01..12)
├── cad/                         # Native FreeCAD assembly (printable parts + reference hardware)
│   └── OpenFIRE_Scope.FCStd
├── docs/                        # Detailed Printing & Assembly Guide (EN + IT)
│   └── PRINTING_AND_ASSEMBLY.md
├── images/                      # Real 360° turntable GIF, printed photos, CAD renders & build plate
├── README.md                    # Documentation (English + Italiano)
└── LICENSE                      # GNU General Public License v3.0
```

### Bill of Materials (BOM)

#### Electronics
| Component | Specification | Qty |
| :--- | :--- | :---: |
| **Microcontroller** | Waveshare **ESP32-C5-Zero** (`28.00 × 18.00 mm`, Wi-Fi 6 5 GHz, USB-C) | 1 |
| **Round Display** | **1.28" GC9A01 IPS** (`Ø38 mm` PCB, 240×240, straight 7-pin male header) | 1 |
| **Power Switch** | **SS12D00G3** (or G4) micro slide switch (`3.5–3.7 × 8.5–8.6 mm` body) | 1 |
| **Rail Connector** *(optional)* | 4-pin magnetic pogo-pin connector (`17.54 × 4.0 mm` body, `19.54 mm` flange) | 1 |
| **Internal Wiring** | Flexible **28–30 AWG silicone wire** (recommended for compact routing) | ~1 m |

#### Hardware & Fasteners
| Fastener | Location | Qty |
| :--- | :--- | :---: |
| **M3 × 25 mm** DIN 912 socket head screws *(black oxide recommended)* | Picatinny clamp (`05` → `01`) | 2 |
| **M3** DIN 934 hex nuts | Captive hex pockets on right flank of `01` | 2 |
| **M3 × 4 mm** or **M3 × 5 mm** brass heat-set inserts (`OD 4.5–5.0 mm`) | Front objective bell (`02`, `Ø4.10 mm` pilot holes) | 2 |
| **M3 × 8 mm** (or `M3 × 10 mm`) socket head screws | Front bell locking (`01` → `02`) | 2 |
| **Ø34.0 mm × 1.5–2.0 mm** flat watch/optical glass *(optional, aesthetic)* | Rear ocular lens seat behind `04` | 1 |

### Quick Start: 3D Printing & Assembly

See the full step-by-step guide: 📘 **[Printing & Assembly Guide (English)](docs/PRINTING_AND_ASSEMBLY.md#-english)**

| Plate File | Contents | Use Case |
| :--- | :--- | :--- |
| [`OpenFIRE_Scope_Complete_Plate.3mf`](3mf/OpenFIRE_Scope_Complete_Plate.3mf) | **12 parts** (full scope + 2 accent rings + 6 cm test rail) | Single-plate monochrome or multi-color (AMS / ACE Pro) print |
| [`OpenFIRE_Scope_Main_Plate.3mf`](3mf/OpenFIRE_Scope_Main_Plate.3mf) | **10 parts** (full scope + 6 cm test rail) | Main body in matte black / CF |
| [`OpenFIRE_Scope_Accent_Rings.3mf`](3mf/OpenFIRE_Scope_Accent_Rings.3mf) | **2 parts** (`10` & `11` accent rings) | Quick ~5 min accent color print |

**Recommended baseline settings**: `0.16 mm` layer height · `3` walls · `20%` Gyroid infill · **Tree Supports (Slim — On build plate only)** · `5 mm` outer brim on tall parts (`01`, `02`, `05`) · **PLA Matte Black** or **PLA-CF / PETG-CF** for an anodized aluminum look.

### Customization (FreeCAD)

The complete assembly — including all 12 printable parts and the 4 reference electronics models (`GC9A01`, `ESP32-C5-Zero`, `SS12D00G3`, 4-pin magnetic pogo) — is provided in [`cad/OpenFIRE_Scope.FCStd`](cad/OpenFIRE_Scope.FCStd) (created with **FreeCAD 26.3**, compatible with FreeCAD 1.0+).

### OpenFIRE ESP32 Ecosystem

This 3D enclosure is part of the **OpenFIRE ESP32** ecosystem — explore the companion projects for firmware, host software, and documentation:

| Project | Description | Link |
| :--- | :--- | :--- |
| **🌐 OpenFIRE ESP32 Hub** | Main project hub, overview, guides & ecosystem documentation | [alessandro-satanassi.github.io/OpenFIRE-ESP32](https://alessandro-satanassi.github.io/OpenFIRE-ESP32) |
| **⚡ OpenFIRE-Firmware-ESP32** | Main ESP32 / ESP32-C5 firmware repository for OpenFIRE lightguns & wireless scope | [github.com/alessandro-satanassi/OpenFIRE-Firmware-ESP32](https://github.com/alessandro-satanassi/OpenFIRE-Firmware-ESP32) |
| **🖥️ OpenFIRE-Scope-Daemon** | Host daemon streaming live crosshair/game telemetry to the wireless scope | [github.com/alessandro-satanassi/OpenFIRE-Scope-Daemon](https://github.com/alessandro-satanassi/OpenFIRE-Scope-Daemon) |
| **📐 OpenFIRE-Scope-3D** *(this repo)* | 3D-printable tactical LPVO enclosure (STL, 3MF, FreeCAD assembly) | — |

### License

This project is released under the **GNU General Public License v3.0 (GPL-3.0)** — see the [LICENSE](LICENSE) file for details.

---

## 🇮🇹 Italiano

**Scocca stampabile 3D per mirino tattico wireless LPVO** progettata per **lightgun OpenFIRE** — costruita attorno a un **display tondo IPS da 1.28" (GC9A01)**, una scheda **Waveshare ESP32-C5-Zero (Wi-Fi 6 / 5 GHz)**, un **vero attacco Picatinny MIL-STD-1913 a doppia coda di rondine** e un **montaggio meccanico senza colla**.

> 📸 **Foto reali:** L'animazione 360° in cima alla pagina e le 4 foto nella galleria sono **tratte da foto reali** di un prototipo effettivamente stampato in 3D e assemblato (PLA Nero + anelli Verde Neon, scontornate su sfondo studio scuro — non sono render 3D).

### Caratteristiche Principali

- **Silhouette Tattica LPVO Reale (`163.5 mm` lunghezza totale)** — Campana anteriore snella (`Ø36 / Ø38 mm` ghiera AO), blocco centrale fresato CNC, oculare sniper conico con leva throw-lever zigrinata a 45° stile Nightforce-PTL e anelli elastici bicolore opzionali a scatto.
- **Campana Anteriore 100% Cava (`Ø24.8 mm`)** — Condotto anteriore completamente aperto davanti all'antenna ceramica 5 GHz dell'ESP32-C5 per massimizzare il segnale Wi-Fi 6 e favorire la dissipazione del calore.
- **Vero Attacco Picatinny MIL-STD-1913 a Doppia Coda di Rondine** — Base compatta da `39 mm` (`30.0 mm` = 3 passi Picatinny esatti) serrata con `2×` viti `M3×25` passanti direttamente dentro le scanalature del rail (doppio perno anti-rinculo in acciaio) su dadi esagonali `M3` prigionieri, con collari tattici simmetrici su entrambi i fianchi.
- **Interni Meccanici di Precisione Senza Colla**:
  - **Camera a scorrimento per GC9A01** compatibile con l'header maschio 7-pin dritto già saldato di fabbrica.
  - **Culla anti-rotazione per ESP32-C5-Zero (`09`)** quotata sul disegno ufficiale Waveshare (`28.00 × 18.00 mm`) — blocca solo gli angoli inferiori e la punta USB-C sporgente (`1.4 mm`), lasciando **100% liberi tutti i 18 pin (9+9), i pulsanti `BOOT`/`RST`, il LED RGB e il modulo RF**, centrando la porta USB-C dritta sotto il tappo della torretta superiore (`03`).
  - **Sede interruttore di accensione (`SS12D00G3`)** con inserimento dall'alto, blocco meccanico su 6 assi tramite dente a L e raccordo continuo a 45° integrato nella campana anteriore (`02`), che si fonde a filo con le guance di `01` in un unico blocco monolitico.
  - **Fermo a baionetta (`12`)** a base piana che impedisce al connettore magnetico pogo 4-pin di sollevarsi.
  - **Sede lente estetica posteriore opzionale (`Ø34.0 mm`)** bloccata dalla ghiera diottrica zigrinata (`04`).
- **Assieme Nativo FreeCAD Incluso** — Apri [`cad/OpenFIRE_Scope.FCStd`](cad/OpenFIRE_Scope.FCStd) direttamente in **FreeCAD 1.0+ / 26.3** (include tutti i 12 pezzi stampabili + i 4 modelli hardware di riferimento per eventuali remix).

### Lista Materiali (BOM)

#### Elettronica
| Componente | Specifiche | Qtà |
| :--- | :--- | :---: |
| **Microcontrollore** | Waveshare **ESP32-C5-Zero** (`28.00 × 18.00 mm`, Wi-Fi 6 5 GHz, USB-C) | 1 |
| **Display Tondo** | **GC9A01 IPS 1.28"** (`Ø38 mm` PCB, 240×240, con header maschio 7-pin dritto) | 1 |
| **Interruttore** | Micro-switch a slitta **SS12D00G3** (o G4, corpo `3.5–3.7 × 8.5–8.6 mm`) | 1 |
| **Connettore Rail** *(opzionale)* | Connettore magnetico pogo 4-pin (corpo `17.54 × 4.0 mm`, flangia `19.54 mm`) | 1 |
| **Cablaggio Interno** | Cavo flessibile in **silicone 28–30 AWG** (consigliato per cablaggio pulito) | ~1 m |

#### Viteria e Ferramenta
| Componente | Posizione | Qtà |
| :--- | :--- | :---: |
| Viti brugola **M3 × 25 mm** DIN 912 *(consigliate nere brunite)* | Morsetto Picatinny (`05` → `01`) | 2 |
| Dadi esagonali **M3** DIN 934 | Sedi esagonali prigioniere sul lato destro di `01` | 2 |
| Inserti filettati in ottone **M3 × 4 mm** o **M3 × 5 mm** (`OD 4.5–5.0 mm`) | Campana anteriore (`02`, fori pilota `Ø4.10 mm`) | 2 |
| Viti brugola **M3 × 8 mm** (o `M3 × 10 mm`) | Fissaggio campana anteriore (`01` → `02`) | 2 |
| Vetrino piatto da orologio/ottico **Ø34.0 mm × 1.5–2.0 mm** *(opzionale)* | Sede lente estetica nell'oculare dietro `04` | 1 |

### Avvio Rapido: Stampa 3D e Montaggio

Consulta la guida completa passo-passo: 📗 **[Guida Stampa e Montaggio (Italiano)](docs/PRINTING_AND_ASSEMBLY.md#-italiano)**

| File Piatto | Contenuto | Utilizzo |
| :--- | :--- | :--- |
| [`OpenFIRE_Scope_Complete_Plate.3mf`](3mf/OpenFIRE_Scope_Complete_Plate.3mf) | **12 pezzi** (mirino completo + 2 anelli colore + rail test 6 cm) | Stampa completa su singolo piatto (monocolore o multicolore AMS / ACE Pro) |
| [`OpenFIRE_Scope_Main_Plate.3mf`](3mf/OpenFIRE_Scope_Main_Plate.3mf) | **10 pezzi** (mirino completo + rail test 6 cm) | Corpo principale in nero opaco / CF |
| [`OpenFIRE_Scope_Accent_Rings.3mf`](3mf/OpenFIRE_Scope_Accent_Rings.3mf) | **2 pezzi** (anelli `10` e `11`) | Stampa rapida (~5 min) nel colore di accento |

**Impostazioni base consigliate**: layer `0.16 mm` · `3` pareti · infill `20%` Gyroid · **Supporti ad Albero (Slim — Solo dal piatto)** · Brim esterno `5 mm` sui pezzi alti (`01`, `02`, `05`) · **PLA Matte Nero** o **PLA-CF / PETG-CF** per un effetto alluminio anodizzato realistico.

### Personalizzazione (FreeCAD)

L'intero assieme — comprensivo dei 12 pezzi stampabili e dei 4 modelli elettronici di riferimento (`GC9A01`, `ESP32-C5-Zero`, `SS12D00G3`, connettore magnetico 4-pin) — è incluso in [`cad/OpenFIRE_Scope.FCStd`](cad/OpenFIRE_Scope.FCStd) (creato con **FreeCAD 26.3**, compatibile con FreeCAD 1.0+).

### Ecosistema OpenFIRE ESP32

Questa scocca 3D fa parte dell'ecosistema **OpenFIRE ESP32** — qui trovi l'hub principale, il firmware e il demone host dedicati al mirino wireless:

| Progetto | Descrizione | Link |
| :--- | :--- | :--- |
| **🌐 Hub OpenFIRE ESP32** | Portale principale dell'ecosistema OpenFIRE ESP32, guide e panoramica completa | [alessandro-satanassi.github.io/OpenFIRE-ESP32](https://alessandro-satanassi.github.io/OpenFIRE-ESP32) |
| **⚡ OpenFIRE-Firmware-ESP32** | Repository principale del firmware ESP32 / ESP32-C5 per lightgun OpenFIRE e mirino | [github.com/alessandro-satanassi/OpenFIRE-Firmware-ESP32](https://github.com/alessandro-satanassi/OpenFIRE-Firmware-ESP32) |
| **🖥️ OpenFIRE-Scope-Daemon** | Demone host per inviare video/mirino e telemetria al mirino wireless | [github.com/alessandro-satanassi/OpenFIRE-Scope-Daemon](https://github.com/alessandro-satanassi/OpenFIRE-Scope-Daemon) |
| **📐 OpenFIRE-Scope-3D** *(questo repo)* | Scocca tattica LPVO stampabile 3D (STL, 3MF, assieme FreeCAD) | — |

### Licenza

Questo progetto è distribuito con licenza **GNU General Public License v3.0 (GPL-3.0)** — vedi il file [LICENSE](LICENSE) per i dettagli.
