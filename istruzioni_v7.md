# OpenFIRE Prism Scope v7 — Final LPVO Sleek Tactical Edition (Anycubic Kobra S1)

Progetto definitivo **v7** generato nativamente in **FreeCAD 26.3** (mantenendo intatti tutti i file della v6), con tutti i **`12/12` pezzi stampabili** e **`4/4` ingombri elettronici** verificati automaticamente (`solids=1`, `valid=True`) e ottimizzati per ugello `0.4 mm`.

![Vista 3D Anteriore Sinistra](OpenFIRE_Prism_Scope_v7_3D.png)
![Vista 3D Anteriore Destra](OpenFIRE_Prism_Scope_v7_Right.png)
![Vista 3D Oculare Sinistra](OpenFIRE_Prism_Scope_v7_Ocular.png)
![Vista 3D Oculare Destra](OpenFIRE_Prism_Scope_v7_Ocular_Right.png)
![Profilo Laterale](OpenFIRE_Prism_Scope_v7_Side.png)
![Sezione Interna](OpenFIRE_Prism_Scope_v7_Cutaway.png)

---

## Novità chiave della v7 rispetto alla v6
1. **Campana anteriore snella stile LPVO (`02_Scope_Front_Bell` — Proposta B `Ø38.0 / Ø36.0 mm`) e 100% CAVA**:
   - Stesso stile *Spec-Ops Tactical AO* (tubo `Ø30.0 mm`, `4` tasche sul raccordo, `18` scanalature sulla ghiera AO, anello colore sul bordo), ma con diametro finale ridotto a **`Ø38.0 mm` sulla ghiera AO / `Ø36.0 mm` sul bordo** per una linea molto più filante e veloce sulla lightgun (stessa lunghezza complessiva esatta di **`163.5 mm`**).
   - **Interno completamente aperto e passante (`Ø24.8 mm` continuo, senza cono chiuso)** e **innesto di precisione senza gioco (`Ø38.36 mm` + 5 micro-nervature di centraggio a `Ø38.56 mm` nella sede `Ø38.60 mm` + linguetta `23.50 mm` + invito a `45°`)**: si inserisce bello preciso senza giochi né oscillazioni, pronto per i `2×` inserti termici `M3`.
2. **Oculare posteriore conico slanciato (`01_Scope_Main_Body` — Proposta 2 `Sniper Slanciato`)**:
   - Ghiera zoom + **pirolo PTL zigrinato a `45°`** spostati di `+3.0 mm` verso l'occhio (`X = 38.0..47.0 mm`) per dare più respiro al tubo snello `Ø34.4 mm` accanto al blocco centrale.
   - Subito dopo la ghiera zoom scende a una gola snella da **`Ø34.8 mm`** e apre una **conicità scolpita di `16.0 mm` (`Ø34.8 → Ø40.6 mm`)** fino a ridosso del bordo, con l'**anello colore posteriore spostato verso l'occhio (`X = 67.2 mm`)** in perfetta simmetria con quello anteriore.
   - Pareti verificate **`≥ 2.2 mm`** nella zona stretta e **`≥ 2.0 mm`** sotto la gola anello, **zero vignettatura** sul display `Ø32.4 mm`, piena compatibilità con la lente facoltativa **`Ø34.0 mm`** e con la ghiera diottrica `04`.
3. **Anelli estetici bicolore con vero effetto elastico (`10` e `11`) + Incastri a pressione tarati su `04`, `07`, `08` e `03`**:
   - Anelli `10` e `11`: diametro interno sottodimensionato di **`-0.60 mm`** (`-0.30 mm` di precarico radiale elastico, taglio a riposo `1.2 mm`, spessore radiale `1.05–1.15 mm`) → si allargano facilmente sopra il bordo (`~0.36%` di deformazione, sicuri in PLA e PETG) e **rimangono bloccati a filo con tensione elastica senza uscire**.
   - Ghiera posteriore `04_Scope_Rear_Diopter_Ring`: innesto **`Ø35.84 mm`** (invito smussato `45°`) + **6 micro-nervature assiali** fino a `Ø36.08 mm` nella sede `Ø36.00 mm` → presa salda, sfilabile a mano per inserire la lente `Ø34 mm`, zero supporti.
   - Rotelle laterali `07_Turret_Left_Dial` e `08_Turret_Right_Windage`: innesto portato da `Ø10.70 mm` a **`Ø11.04 mm`** + **6 nervature di serraggio** fino a **`Ø11.32 mm`** nella sede `Ø11.20 mm` e **accorciato di `1.85 mm`** (fermo a `Y = ±19.45 mm`, `0.50 mm` libero dal supporto cilindrico `09` e `0.15 mm` fuori dalla camera display) → incastro molto saldo che non esce mai e non tocca mai l'interno!
   - Torretta superiore USB-C `03_Scope_Top_Turret_Cap`: innesto portato da `Ø15.50 mm` a **`Ø15.80 mm`** + **6 micro-nervature** fino a **`Ø16.06 mm`** nella sede `Ø16.00 mm` → ben ferma ma sempre rimovibile a mano per accedere alla porta USB-C. *(Tutti e 4 i pezzi modificati montano anche sul corpo `01` v6 senza doverlo ristampare!)*

---

## Caratteristiche confermate (blocco centrale & elettronica reale)
- **Lunghezza totale `163.5 mm`** (`83.5 mm` lato obiettivo + `80.0 mm` lato oculare = `1.04:1`).
- **Blocco centrale fresato CNC 100% simmetrico (`33.0 × 43.2 mm`)**: smussi a `45°`, collarini conici su tutte e 3 le torrette, triple feritoie tech a `45°`, torrette a doppio gradino con **`24` micro-tacche MIL** e sedi esagonali *zero-stop* (`03` per accesso USB-C, `08` a destra, rotella a moneta `07` a sinistra).
- **Base Picatinny MIL-STD-1913 ultra-corta (`39.0 mm`, 3 slot / passo `30.0 mm`) con vero attacco a doppia coda di rondine a `45°`**: connettore magnetico 4-pin pogo (`20 mm`), scassi laterali stile Spuhr simmetrici e ganascia tattica `05` a doppia gola `45°` (aggancia sotto il rail e sopra la flangia di `01`, serrata da `2×` viti passanti `M3×25` dentro gli slot del Picatinny + `2×` dadi `M3` esagonali antirotazione).
- **Vano elettronica verificato su hardware reale (con pin header 7 pin già saldato!)**:
  - Camera frontale **`Ø38.6 mm` + vano inferiore `23.8 mm`**: il display **GC9A01 1.28"** entra dritto da davanti senza dissaldare il pettine maschio a 7 pin (`8.54 mm`), con `~17 mm` liberi dietro al PCB per saldature dirette o test con cavetti DuPont femmina.
  - **Micro-interruttore di accensione SS12D00G3 / G4** (`0.5 A @ 50 V DC`, **Proposta 1 — sede a "U" drop-in dall'alto**): si cala dritto dall'alto in 2 secondi nella sede frontale aperta a "U" (`9.4 × 4.8 mm`, con canale posteriore aperto da `7.4 mm` per i 3 piedini + fili) e viene poi chiuso e bloccato su tutti i 6 lati senza colla dal **coperchio a "L" integrato** su `02_Scope_Front_Bell` *(corsa di inserimento verificata booleana = `0.000 mm³` di interferenza!)*.
  - **ESP32-C5-Zero** alloggiato nella nuova culla monolitica senza colla `09_Internal_Spacer_Lock` (spostata avanti a `X = -1.5 mm`, USB-C centrata sotto la torretta `03` con gola allargata per qualsiasi cavo USB-C fino a `13 × 7.5 mm`, antenna ceramica `5 GHz` rivolta verso la campana cava, **`8.0 mm` di vano posteriore completamente libero** dietro al PCB per saldare da dietro tutti i `10` cavi + **passaggio inferiore aperto da `13.6 mm`** tra le due piccole battute d'angolo anti-spinta USB-C).
  - **Blocco meccanico connettore magnetico 4-pin (`12_Mag_Connector_Lock`)**: ponticello a **baionetta** piatto (`18.8 × 10.8 × 3.1 mm`, stampa in ~2 minuti, zero supporti) con finestra centrale da `12.8 × 4.8 mm` per i 4 fili (`VCC / GND / UART+ / UART-`). Si cala dritto dall'alto nei 4 inviti e si spinge indietro di **`2.5 mm`** sotto 4 tetti pieni di `01_Scope_Main_Body` → blocca il connettore sia verso il basso che verso l'alto senza colla, restando `+2.8 mm` sotto i pin del display e `+1.15 mm` dietro i piedini dello switch.
- **Predisposizione lente estetica facoltativa (lato occhio)**: qualsiasi vetro tondo standard **`Ø34.0 mm`** (spessore `1.5–3.0 mm`), trattenuto dalla ghiera `04_Scope_Rear_Diopter_Ring`.

---

## File nella cartella (v7)
- **Piatti pronti da stampare `.3mf` (Anycubic Kobra S1 `250 × 250 mm`, pezzi già orientati a `Z = 0.000 mm`)**:
  - `OpenFIRE_Prism_Scope_v7_Piatto_Principale.3mf` — i **9 pezzi del corpo** in nero opaco (`01, 02, 03, 04, 05, 07, 08, 09, 12`).
  - `OpenFIRE_Prism_Scope_v7_Piatto_Anelli_Colore.3mf` — i **2 anelli elastici a scatto** (`10, 11`, stampa da ~2 minuti nel colore scelto).
  - `OpenFIRE_Prism_Scope_v7_Piatto_Completo.3mf` — **tutti gli 11 pezzi da stampare insieme** come oggetti separati (ideale per ACE Pro multicolore o stampa unica monocolore).
- **Progetto nativo FreeCAD 26.3**: `OpenFIRE_Prism_Scope_v7_PrintReady.FCStd`
- **Script parametrico portatile**: `build_prism_scope_v7.py` *(rigenerabile con `"C:\Program Files\FreeCAD 26.3\bin\FreeCADCmd.exe" build_prism_scope_v7.py`)*
- **Cartella STL singoli**: `prism_scope_v7_stls/` (`28` file totali)
  - `01_Scope_Main_Body.stl` (`94.0 × 46.0 × 69.8 mm`)
  - `02_Scope_Front_Bell.stl` (`73.5 × 38.4 × 49.1 mm`)
  - `03_Scope_Top_Turret_Cap.stl` (`22.8 × 22.8 × 14.7 mm`)
  - `04_Scope_Rear_Diopter_Ring.stl` (`10.3 × 40.4 × 40.4 mm`)
  - `05_Picatinny_Clamp_Jaw.stl` (`39.0 × 8.8 × 8.5 mm`)
  - `06_Picatinny_Rail_Test.stl` (`56.0 × 21.2 × 10.5 mm`) — *solo rail di test da banco (NON serve per il montaggio sull'arma)*
  - `07_Turret_Left_Dial.stl` (`22.8 × 11.8 × 22.8 mm`)
  - `08_Turret_Right_Windage.stl` (`21.6 × 11.8 × 21.6 mm`)
  - `09_Internal_Spacer_Lock.stl` (`16.9 × 37.9 × 34.8 mm`)
  - `10_Accent_Ring_Front.stl` (`1.8 × 35.5 × 35.5 mm` a riposo → monta a filo `Ø36.0 mm`)
  - `11_Accent_Ring_Rear.stl` (`1.8 × 40.1 × 40.1 mm` a riposo → monta a filo `Ø40.6 mm`)
  - `12_Mag_Connector_Lock.stl` (`18.8 × 10.8 × 3.1 mm`) — *fermo a baionetta per connettore magnetico 4-pin*
  - `REF_*.stl` (`4` ingombri elettronica) e `CUT_*.stl` (`12` viste in sezione) — *NON stampare*

---

## Guida alla stampa 3D (Anycubic Slicer Next — Kobra S1)

![Anteprima Piatto di Stampa 3MF v7](OpenFIRE_Prism_Scope_v7_Piatto_Stampa.png)

### Quali file stampare (e quali NO)
- **DA STAMPARE (`11` pezzi, già disposti nei `.3mf`)**: `01`, `02`, `03`, `04`, `05`, `07`, `08`, `09`, `12` + gli opzionali `10` e `11` (se non monti gli anelli colorati restano due gole nere pulite).
- **NON STAMPARE**: `06_Picatinny_Rail_Test.stl` (solo rail di prova da banco), tutti i `REF_*.stl` e tutti i `CUT_*.stl`.

### Impostazioni consigliate HQ in Anycubic Slicer Next *(salvale 1 volta come profilo `"OpenFIRE_Scope_0.16_HQ"`)*
- **Scheda Qualità**:
  - **Altezza layer**: **`0.16 mm`** | **Altezza primo layer**: `0.20 mm`
  - **Generatore pareti**: **`Arachne`** *(rende ultra-nitide le `24` micro-tacche MIL, le feritoie a `45°` e le nervature di incastro)*
  - **Posizione cucitura (Seam)**: **`Allineata` / `Posteriore`** *(evita puntini sparsi sui tubi cilindrici)*
  - **Stiratura (Ironing)**: **`Tutte le superfici superiori`** *(o solo per-oggetto su `03`, `07`, `08`)* — flusso `15%`, velocità `30 mm/s`, spaziatura `0.15 mm` *(liscia a specchio la faccia delle torrette!)*
- **Scheda Resistenza**:
  - **Pareti (Perimetri)**: `4` | **Riempimento**: `20%` **Gyroid**
- **Scheda Supporti**:
  - **Abilita supporto**: **Sì** | **Tipo**: **`Albero (auto)`** | **Stile**: **`Albero organico`** (o `Albero sottile`)
  - **Solo sul piatto di stampa (On build plate only)**: **ATTIVO** *(lascia pulito l'interno di tubi e camere!)*
  - **Angolo soglia**: **`45°`**
  - **Distanza Z superiore (Top Z distance)**: **`0.20 mm`** *(si staccano puliti senza rovinare lo smusso frontale di `01`!)*
  - **Layer interfaccia superiori**: **`3`** | **Pattern interfaccia**: **`Rettilineo`** | **Spaziatura interfaccia**: **`0.2 mm`**
- **Scheda Altro (Adesione)**:
  - **Tipo Brim**: **`Solo brim esterno`**, larghezza **`6 mm`**, distanza oggetto-brim **`0.15 mm`**
  - *(Opzionale per-oggetto in scheda Oggetti)*: imposta **Brim = Nessuno** e **Supporti = Off** su `10_Accent_Ring_Front`, `11_Accent_Ring_Rear`, `12_Mag_Connector_Lock`, `04_Scope_Rear_Diopter_Ring` e `09_Internal_Spacer_Lock`.
- **Materiale consigliato per effetto alluminio anodizzato**: **PLA Matte Black** o **PLA-CF / PETG Matte Black** (+ colore a scelta per gli anelli `10` e `11`).

### Orientamento e supporti pezzo per pezzo (già applicati nei `.3mf`)

| Pezzo | Orientamento sul piatto | Supporti | Note tecniche |
| :--- | :--- | :--- | :--- |
| **`01_Scope_Main_Body`** | **Verticale — fronte/Picatinny IN BASSO** (`-X` sul piatto) | **Sì — Albero, solo sul piatto** | Baricentro basso e appoggio ampio (`283 mm²`): blocco centrale e base Picatinny poggiano sul piatto (zero alberi alti `55 mm`). Il nuovo cono oculare (`~10°`) e la gola dietro la ghiera zoom sono 100% autoportanti; i supporti reggono solo i `3 mm` frontali (nascosti da `02`), il gradino interno display e il piccolo pirolo PTL. |
| **`02_Scope_Front_Bell`** | **Verticale — bordo obiettivo IN BASSO** (`-X` sul piatto) | **Sì — Albero, solo sul piatto** | Senza cono chiuso, l'interno passante è 100% privo di sbalzi e tutta la ghiera AO esterna esce perfetta senza segni di supporti. Serve solo un piccolo albero esterno sotto la linguetta posteriore nascosta + **Brim `5–6 mm`**. |
| **`03_Scope_Top_Turret_Cap`**<br>**`07_Turret_Left_Dial`**<br>**`08_Turret_Right_Windage`** | **Verticali — innesto in basso**, faccia estetica in alto | **Sì — Albero, solo sul piatto** | Sedi esagonali *zero-stop*, fessura a moneta e 24 micro-tacche rivolte verso l'alto alla massima nitidezza; il supporto tocca solo il bordino inferiore nascosto. |
| **`04_Scope_Rear_Diopter_Ring`** | **Piatto — ghiera larga sul piatto** (`+X` in basso) | **Nessuno** | `0 mm²` di sbalzi, stampa pulitissima. |
| **`05_Picatinny_Clamp_Jaw`** | **Orizzontale — faccia piatta inferiore sul piatto** (`246 mm²`) | **Nessuno** | Doppia coda di rondine a `45°` autoportante, base ampia e stabilissima. |
| **`09_Internal_Spacer_Lock`** | **Verticale — faccia anteriore piatta sul piatto** (`-X` giù, `388 mm²`) | **Nessuno** | Nuova culla 4-angoli per Waveshare ESP32-C5-Zero (`28 × 18 mm`) con vano posteriore `9 mm` e passaggio cavi inferiore da `13.6 mm`: si stampa pulita senza supporti. |
| **`10_Accent_Ring_Front`**<br>**`11_Accent_Ring_Rear`** | **Piatti** (`1.75 mm` di spessore) | **Nessuno** | Zero supporti e zero brim (~2 minuti di stampa). Montare col taglio rivolto verso il basso (ore 6) così resta nascosto sotto il tubo! |
| **`12_Mag_Connector_Lock`** | **Piatto** (`3.1 mm` di altezza, fondo piatto) | **Nessuno** | `0.00 mm²` di sbalzi (~2 minuti di stampa). Si cala nei 4 inviti sopra il connettore magnetico e si spinge indietro di `2.5 mm`. |

---

## Viteria e montaggio
- **Serraggio Picatinny (`01` + `05`)**: `2×` viti passanti **`M3×25`** a testa cilindrica (DIN 912, passano pulite da parte a parte dentro gli slot del rail Picatinny!) + `2×` dadi esagonali **`M3`** nelle **vere sedi esagonali antirotazione (`5.75 mm` chiave)** sul lato destro di `01_Scope_Main_Body` — i dadi non girano mai a vuoto e la doppia coda di rondine blocca entrambi i lati del mirino sul rail come una morsa!
- **Bloccaggio campana anteriore (`01` + `02`) con inserti termici in ottone**:
  - `2×` **inserti filettati in ottone `M3 × 4 mm` oppure `M3 × 5 mm`** (diametro esterno standard `Ø4.5–5.0 mm`, es. standard/Voron/Ruthex) da inserire a caldo nei due fori **`Ø4.10 mm × 5.5 mm`** con invito svasato sull'innesto di `02_Scope_Front_Bell` *(saldatore a ~210–220 °C per PLA, ~240–250 °C per PETG)*.
  - `2×` **viti `M3 × 10`** (o `M3 × 8` con inserti `M3×4`) a testa cilindrica (DIN 912) o bombata, che passano libere nei due fori passanti **`Ø3.40 mm`** (con svaso testa `Ø5.90 mm`) sul blocco `01_Scope_Main_Body`.
- **Lente estetica facoltativa**: vetro tondo standard **`Ø34.0 mm`** (spessore `1.5–3.0 mm`), trattenuto a pressione dall'anello `04_Scope_Rear_Diopter_Ring`.
- **Ordine di assemblaggio**: inserire a caldo i `2×` inserti `M3` su `02_Scope_Front_Bell` → saldare i 4 fili (`VCC, GND, UART+, UART-`) sul connettore magnetico 4-pin e calarlo dall'alto nella sede di `01` → far passare i 4 fili nella finestra centrale di **`12_Mag_Connector_Lock`**, calarlo nei 4 inviti e spingerlo indietro di `2.5 mm` finché si blocca sotto i 4 tetti pieni → saldare 2 fili morbidi (`26–28 AWG`) sull'interruttore **SS12D00G3/G4** e calarlo dall'alto nella sede a "U" frontale → collegare `+5V` tramite l'interruttore → inserire il display `GC9A01` (con pettine 7 pin intatto) dritto da davanti → saldare i cavi sul retro dell'`ESP32-C5-Zero` e inserirlo nella culla `09_Internal_Spacer_Lock` (USB-C in alto, antenna `5 GHz` verso davanti) → inserire `02_Scope_Front_Bell` (il coperchio a "L" chiude e blocca lo switch senza colla) e fissarlo con `2× M3×10` (o `M3×8`) negli inserti → montare rotelle laterali (`07`, `08`), tappo USB-C (`03`), eventuale lente `Ø34 mm` + ghiera diottrica (`04`) → agganciare gli anelli elastici (`10`, `11`) col taglio rivolto in basso (ore 6).
