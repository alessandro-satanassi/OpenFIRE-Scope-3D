# OpenFIRE Prism Scope v6 — Final Collector's Pro CNC Edition (Anycubic Kobra S1)

Progetto definitivo generato nativamente in **FreeCAD 26.3**, con tutti gli **`11/11` pezzi stampabili** e **`4/4` ingombri elettronici** verificati automaticamente (`solids=1`, `valid=True`) e ottimizzati per ugello `0.4 mm`.

![Vista 3D Anteriore Sinistra](OpenFIRE_Prism_Scope_v6_3D.png)
![Vista 3D Anteriore Destra](OpenFIRE_Prism_Scope_v6_Right.png)
![Vista 3D Oculare Sinistra](OpenFIRE_Prism_Scope_v6_Ocular.png)
![Vista 3D Oculare Destra](OpenFIRE_Prism_Scope_v6_Ocular_Right.png)
![Profilo Laterale](OpenFIRE_Prism_Scope_v6_Side.png)
![Sezione Interna](OpenFIRE_Prism_Scope_v6_Cutaway.png)

---

## Caratteristiche e dimensioni definitive
- **Proporzioni reali da ottica tattica compatta (`163.5 mm` totali)**: bilanciamento compatto `1.04:1` rispetto al centro torrette (`83.5 mm` anteriore / `80.0 mm` posteriore) con gerarchia reale dei diametri (**ghiera AO anteriore `Ø45.2 mm` > oculare posteriore `Ø40.6 mm`**).
- **Blocco centrale fresato CNC 100% simmetrico (`33.0 × 42.4 mm`)**: smusso perimetrale continuo a `45°` (`2.2 mm`) davanti e dietro, **collarini conici smussati su tutte e 3 le torrette**, micro-fresature verticali sui fianchi, tacca indice superiore e **triple feritoie tech a `45°`** sulle spalle diagonali superiori.
- **Torrette tattiche a doppio gradino (`03`, `07`, `08`)**: gonnellino inferiore graduato con **`24` micro-tacche MIL/MOA** (su superiore e destra) + corona a `18` scanalature + **sede concentrica *zero-stop* con finta brugola esagonale** su superiore (accesso USB-C) e destra + ghiera incassata con fessura a moneta a sinistra.
- **Base Picatinny MIL-STD-1913 ultra-corta (`39.0 mm`, −17 mm rispetto a v5)**: passo esatto da `30.0 mm` (3 slot Picatinny) con recoil lug integrato attorno al connettore magnetico 4-pin pogo (`20 mm`), **doppio scasso laterale a `45°` stile Spuhr** sul pilone e **ganascia tattica (`05`) con boccole circolari M4 concentriche** e fresatura centrale.
- **Due anelli bicolore a scatto (*Signature Accent Rings*, `10` e `11`)**: si stampano piatti in 2 minuti in qualsiasi colore (Arancione OpenFIRE, Ciano, Rosso, Argento o Nero) e si agganciano a scatto senza colla nelle gole dedicate anteriore e posteriore.
- **Tubi snelli reali su entrambi i lati**:
  - **Anteriore (Spec-Ops Tactical AO, cavità vuota)**: tubo principale **`Ø30.0 mm`** → raccordo a `4` tasche → **ghiera AO massiccia (`Ø45.2 mm`, 18 scanalature)** → bordo paraluce **`Ø42.4 mm`** con **doppio gradino ottico interno**, paratia anti-luce conica autoportante (zero supporti, zero bridge) e fissaggio a filo con 2 viti `M3` radiali (zero flangia).
  - **Posteriore (Tactical Sniper)**: tubo snello **`Ø34.4 mm`** → ghiera zoom godronata (`24` scanalature) con **piolino Throw Lever tondo zigrinato a `45°`** (stile Nightforce PTL, 10 scanalature radiali, autoportante!) → oculare snello **`Ø40.6 mm`** con 4 baffle anti-riflesso interni → ghiera diottrica fine (`36` scanalature).
- **Predisposizione lente estetica facoltativa (lato occhio)**:
  - **Diametro lente standard**: **`Ø34.0 mm`** (sede interna `Ø34.35 mm`, profondità utile per spessori `1.5–3.0 mm`, finestra visiva interna `Ø32.8 mm` > schermo attivo GC9A01 `Ø32.4 mm` → **zero vignettatura**).
  - Va benissimo qualsiasi vetro tondo standard da **`34 mm`** (vetro minerale da orologio o lente piano-convessa/biconvessa da `34 mm`). Se non la monti, l'anello `04_Scope_Rear_Diopter_Ring.stl` si inserisce comunque a filo in modo perfetto.
- **Spazi interni elettronica verificati su componenti reali (con pin header 7 pin saldato!)**:
  - **Camera di inserimento frontale a tutta luce (`Ø38.6 mm` + vano inferiore continuo `23.8 mm`)**: il display **GC9A01 1.28"** entra dritto orizzontalmente dal davanti **senza dover dissaldare il pettine maschio dritto a 7 pin** (`8.54 mm` di sporgenza posteriore)!
  - **Ampio vano posteriore per saldatura e test (`~17 mm` liberi dietro al PCB)**: c'è spazio sia per saldare i fili direttamente sui 7 pin, sia per fare prove collegando veri **cavetti DuPont femmina** prima del montaggio definitivo.
  - **Micro-interruttore di accensione SS12D00G3 / G4 (`0.5 A @ 50 V DC`, Soluzione 1 — bloccato meccanicamente su tutti i 6 lati senza colla!)**: sede dedicata sul fronte basso del pilone (`01_Scope_Main_Body`, `Z = -31.0 mm`), con **spalle di battuta posteriori** che impediscono all'interruttore di rientrare quando lo azioni, **piedino di blocco superiore integrato** sulla campana anteriore `02` e **piedini a saldare posizionati *sopra* il connettore magnetico** con `> 12 mm` di spazio libero per i fili.
  - **ESP32-C5-Zero** alloggiato `9.5 mm` sopra ai 7 pin dentro lo spacer monolitico senza colla (`09_Internal_Spacer_Lock`, `solids=1`, accesso USB-C dalla torretta superiore) + canale cavi verticale verso il connettore magnetico 4-pin.

---

## File nella cartella
- **Piatti pronti da stampare `.3mf` (Anycubic Kobra S1 `250 × 250 mm`, pezzi già orientati a `Z = 0.000 mm`)**:
  - `OpenFIRE_Prism_Scope_v6_Piatto_Principale.3mf` — gli **8 pezzi del corpo** in nero opaco (`01, 02, 03, 04, 05, 07, 08, 09`).
  - `OpenFIRE_Prism_Scope_v6_Piatto_Anelli_Colore.3mf` — i **2 anelli estetici a scatto** (`10, 11`, stampa da ~2 minuti nel colore scelto).
  - `OpenFIRE_Prism_Scope_v6_Piatto_Completo_Tutti10.3mf` — **tutti e 10 i pezzi insieme** come oggetti separati (ideale per ACE Pro multicolore o stampa unica monocolore).
- **Progetto nativo FreeCAD 26.3**: `OpenFIRE_Prism_Scope_v6_PrintReady.FCStd`
- **Script parametrico portatile**: `build_prism_scope_v6.py` *(per rigenerare dopo eventuali modifiche ai parametri, es. `LENS_DIA` o `M3_THREAD_DIA`: `"C:\Program Files\FreeCAD 26.3\bin\FreeCADCmd.exe" build_prism_scope_v6.py`)*
- **Cartella STL singoli**: `prism_scope_v6_stls/` (`26` file totali)
  - `01_Scope_Main_Body.stl` (`94.0 × 46.0 × 70.8 mm`)
  - `02_Scope_Front_Bell.stl` (`73.5 × 45.2 × 51.4 mm`)
  - `03_Scope_Top_Turret_Cap.stl` (`22.8 × 22.8 × 14.7 mm`)
  - `04_Scope_Rear_Diopter_Ring.stl` (`10.3 × 40.4 × 40.4 mm`)
  - `05_Picatinny_Clamp_Jaw.stl` (`39.0 × 8.8 × 9.1 mm`)
  - `06_Picatinny_Rail_Test.stl` (`56.0 × 21.2 × 10.5 mm`) — *solo rail di test da banco (NON serve per il montaggio sull'arma)*
  - `07_Turret_Left_Dial.stl` (`22.8 × 13.6 × 22.8 mm`)
  - `08_Turret_Right_Windage.stl` (`21.6 × 13.6 × 21.6 mm`)
  - `09_Internal_Spacer_Lock.stl` (`16.9 × 37.9 × 34.4 mm`)
  - `10_Accent_Ring_Front.stl` (`1.7 × 42.5 × 42.5 mm`) — *anello colore a scatto anteriore (opzionale)*
  - `11_Accent_Ring_Rear.stl` (`1.7 × 40.7 × 40.7 mm`) — *anello colore a scatto posteriore (opzionale)*
  - `REF_*.stl` (`4` ingombri elettronica: Display + 7 pin, ESP32-C5-Zero, Pogo Magnetico, Interruttore SS12D00G3) e `CUT_*.stl` (`11` viste in sezione) — *NON stampare*

---

## Guida alla stampa 3D (Anycubic Slicer Next — Kobra S1)

![Anteprima Piatto di Stampa 3MF](OpenFIRE_Prism_Scope_v6_Piatto_Stampa.png)

### Quali file stampare (e quali NO)
- **DA STAMPARE (`10` pezzi, già disposti nei `.3mf`)**: `01`, `02`, `03`, `04`, `05`, `07`, `08`, `09` + gli opzionali `10` e `11` (se non monti gli anelli colorati restano due eleganti gole nere).
- **NON STAMPARE**: `06_Picatinny_Rail_Test.stl` (è solo un rail di prova da banco), tutti i `REF_*.stl` e tutti i `CUT_*.stl`.

### Impostazioni consigliate in Anycubic Slicer Next
- **Ugello**: `0.4 mm` | **Altezza layer**: **`0.16 mm`** *(consigliato per le `24` micro-tacche MIL, zigrinatura PTL e sedi esagonali)* oppure `0.20 mm`
- **Pareti (Perimetri)**: `4` | **Riempimento**: `20%` Gyroid | **Materiale**: PLA Matte Black / PETG Matte Black (+ colore a scelta per gli anelli `10` e `11`)
- **Supporti**: **Tipo Albero (Tree / Organico)** + spunta **"Solo sul piatto di stampa" (On build plate only)** + angolo soglia **`45°`**
- **Adesione**: **Brim esterno `5–6 mm`** (utile in particolare per `02_Scope_Front_Bell` e `01_Scope_Main_Body`; se usi il piatto completo da 10 pezzi puoi disattivarlo sui soli `10` e `11` dalle impostazioni per-oggetto)

### Orientamento e supporti pezzo per pezzo (già applicati nei `.3mf`)

| Pezzo | Orientamento sul piatto | Supporti | Note tecniche |
| :--- | :--- | :--- | :--- |
| **`01_Scope_Main_Body`** | **Verticale — fronte/Picatinny IN BASSO** (`-X` sul piatto) | **Sì — Albero, solo sul piatto** | Baricentro bassissimo e base doppia (`283 mm²`): il blocco centrale e la base Picatinny poggiano direttamente sul piatto (zero alberi alti `55 mm`!). I supporti reggono solo i `3 mm` sotto il fronte del blocco (nascosti dalla campana `02`), il gradino interno del vano display (aperto verso il piatto, facilissimo da togliere) e il piccolo pirolo PTL. Il bordo oculare verso l'occhio si stampa in alto senza segni di brim. |
| **`02_Scope_Front_Bell`** | **Verticale — bordo obiettivo IN BASSO** (`-X` sul piatto) | **Sì — Albero, solo sul piatto** | Qui è **molto meglio** lasciare l'obiettivo in basso (non capovolto): l'interno conico è 100% autoportante (zero tetti piani interni) e **tutta la ghiera AO esterna esce perfetta senza segni di supporti**. Serve solo un piccolo albero esterno sotto la linguetta posteriore nascosta + **Brim `5–6 mm`**. |
| **`03_Scope_Top_Turret_Cap`**<br>**`07_Turret_Left_Dial`**<br>**`08_Turret_Right_Windage`** | **Verticali — innesto in basso**, faccia estetica in alto | **Sì — Albero, solo sul piatto** | Le sedi esagonali *zero-stop*, la fessura a moneta e le 24 micro-tacche si stampano rivolte verso l'alto alla massima definizione; il supporto tocca solo il bordino inferiore nascosto. |
| **`04_Scope_Rear_Diopter_Ring`** | **Piatto — ghiera larga sul piatto** (`+X` in basso) | **Nessuno** | `0 mm²` di sbalzi, stampa pulitissima. |
| **`05_Picatinny_Clamp_Jaw`** | **Orizzontale — faccia piatta superiore sul piatto** (`242 mm²`) | **Nessuno** *(o auto)* | Base ampia e stabilissima, profilo Picatinny a `45°` autoportante. |
| **`09_Internal_Spacer_Lock`** | **Verticale — anello piatto sul piatto** | **Nessuno** | Piccolo ponte da `10 mm` autoportante. |
| **`10_Accent_Ring_Front`**<br>**`11_Accent_Ring_Rear`** | **Piatti** (`1.7 mm` di spessore) | **Nessuno** | Zero supporti e zero brim, si stampano in ~2 minuti. |

---

## Viteria e montaggio
- **Serraggio Picatinny (`01` + `05`)**: `2×` viti `M4×25` (o `M4×22`) a testa cilindrica + `2×` dadi esagonali `M4` nelle sedi incassate.
- **Bloccaggio campana anteriore (`01` + `02`)**: `2×` viti `M3×8` autofilettanti (fori `Ø2.75 mm`, oppure `M3_THREAD_DIA = 4.20` per inserti termici) nei due fori laterali bassi del blocco centrale.
- **Lente estetica facoltativa**: vetro tondo standard **`Ø34.0 mm`** (spessore `1.5–3.0 mm`), trattenuto a pressione dall'anello `04_Scope_Rear_Diopter_Ring`.
- **Ordine di assemblaggio**: saldare sul banco 2 fili morbidi (`26–28 AWG` + termorestringente) sull'interruttore **SS12D00G3/G4** → calarlo dall'alto nella sede frontale del pilone (appoggia sulle spalle posteriori) → inserire il connettore magnetico 4-pin nella base e collegare il `+5V` all'interruttore → inserire il display `GC9A01` (con pettine 7 pin intatto!) dritto da davanti → inserire `ESP32-C5-Zero` dentro `09_Internal_Spacer_Lock` (USB-C in alto) → inserire `02_Scope_Front_Bell` (il piedino inferiore blocca dall'alto l'interruttore senza colla!) e fissarlo con `2× M3×8` → montare rotelle laterali (`07`, `08`), tappo USB-C (`03`), eventuale lente `Ø34 mm` + ghiera diottrica (`04`) → agganciare opzionalmente gli anelli bicolore (`10`, `11`).
