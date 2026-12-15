# Printing & Assembly Guide / Guida alla Stampa e al Montaggio

**[🇬🇧 English](#-english)** | **[🇮🇹 Italiano](#-italiano)** | [⬅ Back to README](../README.md)

![Optimized 12-Part Build Plate](../images/build_plate_layout.png)

---

## 🇬🇧 English

### 1. Print Orientation & Part Reference

All parts inside [`3mf/OpenFIRE_Scope_Complete_Plate.3mf`](../3mf/OpenFIRE_Scope_Complete_Plate.3mf) are already pre-oriented, grounded at `Z = 0.000 mm`, and spaced with `>= 12.4 mm` clearance for a `250 × 250 mm` build plate.

| # | STL File | Orientation | Supports | Brim | Notes |
| :-: | :--- | :--- | :---: | :---: | :--- |
| `01` | `01_Scope_Main_Body.stl` | Front Picatinny face down (`-90° Y`) | Tree (build plate only) | **5 mm** | Lowest center of gravity, concentric ocular |
| `02` | `02_Scope_Front_Bell.stl` | Rear spigot face down (`+90° Y`) | Tree (build plate only) | **5 mm** | `594 mm²` bed contact; switch L-cap only `3.7 mm` off bed |
| `03` | `03_Scope_Top_Turret_Cap.stl` | Upright (plug down) | Tree (build plate only) | 5 mm | Decorative top face 100% support-free |
| `04` | `04_Scope_Rear_Diopter_Ring.stl` | Flat (knurled rim down) | **None** | Optional | `0.0 mm²` overhangs; press-fit micro-ribs |
| `05` | `05_Picatinny_Clamp_Jaw.stl` | Standing on short end (`-90° Y`) | Minimal | **5 mm** | Clean 45° dovetails & 3× higher C-clamp tensile strength |
| `06` | `06_Picatinny_Rail_Test.stl` | Flat upright | **None** | None | Optional `60 mm` MIL-STD-1913 test dock |
| `07` | `07_Turret_Left_Dial.stl` | Upright (plug down) | Tree (build plate only) | 5 mm | Coin-slot outer face 100% support-free |
| `08` | `08_Turret_Right_Windage.stl` | Upright (plug down) | Tree (build plate only) | 5 mm | Outer face 100% support-free |
| `09` | `09_Internal_Spacer_Lock.stl` | Front face down (`-90° Y`) | **None** | None | Prints flat (`322 mm²` contact), anti-rotation rails |
| `10` | `10_Accent_Ring_Front.stl` | Flat | **None** | None | Elastic split ring (`-0.60 mm` ID spring preload) |
| `11` | `11_Accent_Ring_Rear.stl` | Flat | **None** | None | Elastic split ring (`-0.60 mm` ID spring preload) |
| `12` | `12_Mag_Connector_Lock.stl` | Flat bottom down | **None** | None | `0.0 mm²` overhangs, ~2 min print |

### 2. Recommended Slicer & Filament Tips

- **Recommended Filament**: **PLA Matte Black**, **PLA-CF**, or **PETG-CF** — matte/CF textures hide layer lines and give an authentic anodized billet aluminum appearance. Print rings `10` & `11` in PLA or PETG (avoid brittle silk PLA for snap-fit rings).
- **Baseline Profile**: Your printer's calibrated default `0.16 mm` profile works great out of the box (`3` walls, `20%` Gyroid infill).
- **Supports**: Enable **Tree Supports (`Tree Slim` / `Tree Auto`) — On build plate only**, `Top Z distance = 0.20 mm` for effortless removal.
- **Bed Adhesion**: Enable **Outer Brim (`5 mm`)** at least on tall parts (`01`, `02`, `05`) and turrets (`03`, `07`, `08`).
- **Hiding the Vertical Seam on Round Barrels** *(OrcaSlicer / Anycubic Slicer Next / Bambu Studio)*:
  1. Use **Seam Painting** to paint a vertical line strictly along the **bottom underside** of `01` and `02` (the side facing the Picatinny rail/barrel) so the seam is completely invisible when mounted.
  2. Optionally enable **Scarf joint seam (`Contour`, length `20 mm`)** under `Quality → Seam` to blend the cylindrical seam by ~85%.

### 3. Step-by-Step Assembly & Wiring

![Internal Cross-Section](../images/internal_cutaway.png)

1. **Dry-Fit the Picatinny Mount (Before Wiring)**: Drop `2× M3` DIN 934 hex nuts into the captive hexagonal pockets inside the two right-side tactical collars of `01`. Test-mount `01` + `05` on the `60 mm` test rail (`06`) or directly on your lightgun's MIL-STD-1913 rail with `2× M3 × 25 mm` DIN 912 screws (`30.0 mm` = 3 slots).
2. **Install Brass Heat-Set Inserts in Front Bell (`02`)**: Press `2× M3 × 4 mm` (or `M3 × 5 mm`, OD `4.5–5.0 mm`) brass heat-set inserts flush into the two `Ø4.10 mm` chamfered pilot holes on the rear spigot of `02`.
3. **Lock the 4-Pin Magnetic Connector (`12`) *(Optional)***: Solder flexible **28–30 AWG silicone wires** (`VCC`, `GND`, `UART+`, `UART-`), seat the connector from underneath `01`, thread the 4 wires through `12_Mag_Connector_Lock`, drop `12` straight into the 4 entry notches, and **slide it backward (`+2.5 mm`)** until the 4 bayonet tabs lock solidly under `01`'s internal roofs.
4. **Drop In the Power Switch (`SS12D00G3`)**: Pre-solder and heat-shrink two silicone leads, then drop the switch **straight down from above** into the front U-slot cradle of `01` (`3.9 × 9.0 mm`).
5. **Wire & Seat the GC9A01 Display + ESP32-C5-Zero (`09`)**:
   - Solder flexible silicone wires to the factory 7-pin header on the **GC9A01** and to the rear pads of the **Waveshare ESP32-C5-Zero** (`09` leaves all 18 pads 100% open front and rear).
   - Slide the **GC9A01** straight into the front of `01` (screen facing rear ocular, 7-pin tab pointing down).
   - Seat the **ESP32-C5-Zero** into `09` with **USB-C UP** and **RF shield / 5 GHz ceramic antenna FORWARD** (bottom sits in the `3.4 mm` lower guides; protruding `1.4 mm` USB-C tip locks into the top collar with zero contact on `BOOT`/`RST` or pins).
   - Slide `09` straight into `01`: its **two bottom anti-rotation skis** engage `01`'s `23.80 mm` lower slot, keeping the USB-C port dead-vertical under the top turret hole.
6. **Close the Front Objective Bell (`02`)**: Slide `02` straight into `01` (its L-cap locks the switch on all 6 axes, its 45° CNC apron blends flush with `01`'s front buttress cheeks, and its 7 crush-ribs self-center with zero play), then fasten with `2× M3 × 8 mm` (or `M3 × 10 mm`) screws.
7. **Turrets, Optional Rear Lens & Elastic Accent Rings**: Press-fit turrets `03` (hand-removable for `12 × 6.6 mm` USB-C cable access), `07`, and `08`; optionally seat a `Ø34.0 × 1.5–2.0 mm` flat glass lens behind `04`; snap accent rings `10` and `11` into their grooves with the tiny split facing downward.

### 4. Firmware & Host Software (OpenFIRE ESP32 Ecosystem)

Once assembled, flash the scope firmware and set up the companion host daemon from the official ecosystem repositories:
- **🌐 OpenFIRE ESP32 Hub**: https://alessandro-satanassi.github.io/OpenFIRE-ESP32
- **⚡ Firmware (`OpenFIRE-Firmware-ESP32`)**: https://github.com/alessandro-satanassi/OpenFIRE-Firmware-ESP32
- **🖥️ Scope Daemon (`OpenFIRE-Scope-Daemon`)**: https://github.com/alessandro-satanassi/OpenFIRE-Scope-Daemon

---

## 🇮🇹 Italiano

### 1. Orientamento di Stampa e Elenco Parti

Tutti i pezzi dentro [`3mf/OpenFIRE_Scope_Complete_Plate.3mf`](../3mf/OpenFIRE_Scope_Complete_Plate.3mf) sono già pre-orientati, appoggiati a `Z = 0.000 mm` e distanziati (`>= 12.4 mm`) per piatti `250 × 250 mm`.

| # | File STL | Orientamento | Supporti | Brim | Note |
| :-: | :--- | :--- | :---: | :---: | :--- |
| `01` | `01_Scope_Main_Body.stl` | Fronte Picatinny in basso (`-90° Y`) | Albero (solo dal piatto) | **5 mm** | Baricentro basso, oculare perfettamente concentrico |
| `02` | `02_Scope_Front_Bell.stl` | Innesto posteriore in basso (`+90° Y`) | Albero (solo dal piatto) | **5 mm** | `594 mm²` appoggio piatto; fermo switch a soli `3.7 mm` dal piatto |
| `03` | `03_Scope_Top_Turret_Cap.stl` | Dritto (piolo in basso) | Albero (solo dal piatto) | 5 mm | Faccia superiore decorata 100% senza supporti |
| `04` | `04_Scope_Rear_Diopter_Ring.stl` | Piatto (ghiera zigrinata in basso) | **Nessuno** | Opzionale | `0.0 mm²` sbalzi; micro-nervature a pressione |
| `05` | `05_Picatinny_Clamp_Jaw.stl` | In verticale sul fianco corto (`-90° Y`) | Minimi | **5 mm** | Code di rondine 45° perfette e resistenza meccanica 3× |
| `06` | `06_Picatinny_Rail_Test.stl` | Piatto dritto | **Nessuno** | Nessuno | Rail di test MIL-STD-1913 da `60 mm` (opzionale) |
| `07` | `07_Turret_Left_Dial.stl` | Dritto (piolo in basso) | Albero (solo dal piatto) | 5 mm | Faccia esterna con taglio cacciavite 100% senza supporti |
| `08` | `08_Turret_Right_Windage.stl` | Dritto (piolo in basso) | Albero (solo dal piatto) | 5 mm | Faccia esterna 100% senza supporti |
| `09` | `09_Internal_Spacer_Lock.stl` | Faccia anteriore in basso (`-90° Y`) | **Nessuno** | Nessuno | Appoggio piatto `322 mm²`, pattini verticali anti-rotazione |
| `10` | `10_Accent_Ring_Front.stl` | Piatto | **Nessuno** | Nessuno | Anello elastico spaccato (precarico `-0.60 mm` su Ø interno) |
| `11` | `11_Accent_Ring_Rear.stl` | Piatto | **Nessuno** | Nessuno | Anello elastico spaccato (precarico `-0.60 mm` su Ø interno) |
| `12` | `12_Mag_Connector_Lock.stl` | Base piana in basso | **Nessuno** | Nessuno | `0.0 mm²` sbalzi, stampa in ~2 minuti |

### 2. Consigli Pratici su Filamento e Slicer

- **Filamento consigliato**: **PLA Matte Nero**, **PLA-CF** o **PETG-CF** — le finiture opache o caricate carbonio mascherano i layer e danno un effetto alluminio anodizzato molto realistico. Stampa gli anelli elastici `10` e `11` in PLA normale o PETG (evita i PLA Silk troppo fragili).
- **Profilo base**: il profilo standard calibrato da `0.16 mm` della tua stampante va già benissimo (`3` pareti, infill `20%` Gyroid).
- **Supporti**: **Albero (`Tree Slim` o `Tree Auto`) — Solo dal piatto**, `Top Z distance = 0.20 mm` per staccarli puliti con le dita.
- **Aderenza al piatto**: attiva **Brim esterno (`5 mm`)** almeno sui 3 pezzi alti (`01`, `02`, `05`) e sulle torrette (`03`, `07`, `08`).
- **Come nascondere la riga verticale (Z-Seam) sui cilindri** *(Anycubic Slicer Next / OrcaSlicer / Bambu Studio)*:
  1. Usa **`Seam painting`** per tracciare la giunzione dritta **sotto la pancia inferiore** di `01` e `02` (il lato rivolto verso la canna/rail): una volta montato sulla lightgun non si vede più.
  2. Attiva facoltativamente **`Scarf joint seam` → `Contour`** (`Scarf length = 20 mm`) in `Quality → Seam` per sfumare la giunzione cilindrica dell'80–90%.

### 3. Montaggio e Cablaggio Passo-Passo

1. **Prova a Secco sul Rail Picatinny (Prima dell'Elettronica)**: Inserisci `2×` dadi esagonali **M3** DIN 934 nelle sedi prigioniere dentro i collari tattici sul lato destro di `01`. Prova a serrare `01` + `05` sul rail di test da `60 mm` (`06`) o sul rail della lightgun con `2×` viti brugola **M3 × 25 mm** DIN 912 (`30.0 mm` = 3 passi standard).
2. **Inserti Filettati in Ottone sulla Campana (`02`)**: Inserisci a caldo a filo `2×` inserti in ottone **M3 × 4 mm** (o **M3 × 5 mm**, `OD 4.5–5.0 mm`) nei due fori pilota da `Ø4.10 mm` sul collare posteriore di `02`.
3. **Blocco del Connettore Magnetico 4-Pin (`12`) *(Opzionale)***: Salda fili flessibili in **silicone 28–30 AWG** (`VCC`, `GND`, `UART+`, `UART-`), inserisci il connettore dal basso in `01`, passa i 4 fili nella finestra di `12_Mag_Connector_Lock`, appoggialo nelle 4 tacche e **spingilo indietro di `2.5 mm`** finché i 4 denti a baionetta si bloccano sotto i tetti interni di `01`.
4. **Inserimento Interruttore (`SS12D00G3`)**: Pre-salda e isola con termorestringente i due fili, poi fai scendere lo switch **dritto dall'alto** nella sede frontale a U di `01` (`3.9 × 9.0 mm`).
5. **Cablaggio e Inserimento Display GC9A01 + ESP32-C5-Zero (`09`)**:
   - Salda i fili in silicone sull'header 7-pin del **GC9A01** e sulle piazzole posteriori del **Waveshare ESP32-C5-Zero** (`09` lascia tutti i 18 pin 100% scoperti davanti e dietro).
   - Fai scorrere il **GC9A01** dritto da davanti dentro `01` (schermo verso l'oculare, linguetta 7-pin verso il basso).
   - Inserisci l'**ESP32-C5-Zero** in `09` con la **porta USB-C verso l'ALTO** e lo **schermo RF / antenna ceramica 5 GHz in AVANTI** (base nelle guide inferiori da `3.4 mm`; punta USB-C sporgente `1.4 mm` bloccata nel collare superiore senza mai toccare `BOOT`, `RST` o i pin).
   - Fai scorrere `09` dritta da davanti in `01`: i **2 pattini inferiori anti-rotazione** si infilano nel binario da `23.80 mm`, mantenendo la porta USB-C perfettamente verticale sotto il foro superiore.
6. **Chiusura della Campana Anteriore (`02`)**: Infila `02` dritta in `01` (il dente a L blocca lo switch su 6 assi, il raccordo a 45° si chiude a filo continuo con le guance frontali di `01` e le 7 micro-nervature autocentrano a zero gioco), poi serra con `2×` viti **M3 × 8 mm** (o **M3 × 10 mm**).
7. **Torrette, Lente Opzionale e Anelli Bicolore**: Inserisci a pressione le torrette `03` (rimovibile a mano per collegare un cavo USB-C standard `12 × 6.6 mm`), `07` e `08`; inserisci l'eventuale vetrino piatto `Ø34.0 × 1.5–2.0 mm` dietro `04`; fai scattare gli anelli colorati `10` e `11` nelle gole con il taglio rivolto verso il basso.

### 4. Firmware e Software Host (Ecosistema OpenFIRE ESP32)

Terminato il montaggio meccanico, carica il firmware sul microcontrollore e configura il demone host dai repository ufficiali dell'ecosistema:
- **🌐 Hub Principale OpenFIRE ESP32**: https://alessandro-satanassi.github.io/OpenFIRE-ESP32
- **⚡ Firmware (`OpenFIRE-Firmware-ESP32`)**: https://github.com/alessandro-satanassi/OpenFIRE-Firmware-ESP32
- **🖥️ Demone Scope (`OpenFIRE-Scope-Daemon`)**: https://github.com/alessandro-satanassi/OpenFIRE-Scope-Daemon
