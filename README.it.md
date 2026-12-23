[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# Braccio robotico da scrivania DENSO VS-050 da stampare

<img src="preview/printed_1to4.jpg" alt="Stampato e montato: la versione 1:4" width="380">

Stampato e montato: la versione 1:4 · [file della versione 1:4](mini_1to4/)

Un modello in scala 1:2.5 del braccio robotico a sei assi DENSO VS-050, con giunti mobili, pensato per la stampa 3D. La forma dei segmenti viene dai modelli 3D ufficiali del VS-050, quindi somiglia al robot vero.

![VS-050 reale (a sinistra) e il modello stampabile (a destra)](preview/compare_home_flange_down.png)

[Altre immagini di anteprima](preview/)

**Versione piccola:** un modello 1:4 con superfici lisce si trova in [`mini_1to4/`](mini_1to4/). È alto 167 mm con la flangia verso il basso, usa circa un quarto della plastica, sta su un solo piatto di stampa e ha una guida di montaggio illustrata.

## Caratteristiche

- Scala 1:2.5 del DENSO VS-050, con forme prese dai modelli ufficiali del VS-050
- 266 mm di altezza nella posizione iniziale con la flangia verso il basso (370 mm con tutti i giunti a 0°)
- 6 giunti mobili: J1 ±170°, J2 ±120°, J3 da −120° a +150°, J4 ±270°, J5 da −110° a +115°, J6 ±360° (autocollisioni verificate via software)
- Ogni pezzo entra in un piano di 256 × 256 mm (progettato per la Bambu Lab P1S)
- Flangia espandibile: Ø20 mm con 4 fori M3 (PCD 13 mm) e un perno di centraggio; piastra utensile opzionale Ø40 mm con 8 fori (PCD 30 mm) e 4 fori (PCD 22 mm) per il tuo effettore finale

## File

Tutti i pezzi in un unico file, oppure un STL per pezzo: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| File | Pezzo | Q.tà | Supporti |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | Base | 1 | Sì |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | Torretta J1 | 1 | Sì |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | Chiavetta J1 | 1 | No |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | Braccio J2 (da stampare sdraiato su un fianco) | 1 | Sì |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | Gomito J3 | 1 | Sì |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | Avambraccio J4 | 1 | Sì |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | Chiavetta J4 | 1 | No |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | Polso J5 | 1 | Sì |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | Flangia J6 | 1 | No |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | Chiavetta J6 | 1 | No |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | Piastra utensile (opzionale) | 1 | No |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | Tappo foro 16 mm (opzionale) | 2 | No |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | Tappo foro 14 mm (opzionale) | 2 | No |

## Viteria

- Vite M3 × 55 mm × 1 (J2), M3 × 45 mm × 1 (J3), M3 × 35 mm × 1 (J5)
- Dado autobloccante M3 con nylon × 3
- Opzionale: viti autofilettanti M3 per fissare la piastra utensile

Stringi le viti di J2, J3 e J5 finché il braccio si muove a mano ma resta in posizione.

## Impostazioni di stampa

- PLA o PETG, strati da 0.2 mm, 3 perimetri
- Supporti ad albero (automatici) per la base e i cinque segmenti del braccio, solo sotto il pezzo
- Base: riempimento 40–50 %, oppure fissala alla scrivania. Con il braccio disteso la base può ribaltarsi
- Altri pezzi: riempimento 15–20 %
- Apri il 3MF in Bambu Studio e usa la disposizione automatica. Servono circa 2 piatti

## Montaggio

1. Metti la torretta J1 sull’albero della base e infila la chiavetta J1 dal lato.
2. Metti il braccio J2 tra le alette di J1, infila la vite M3 × 55 e stringi un dado autobloccante.
3. Monta il gomito J3 all’estremità di J2 con la vite M3 × 45.
4. Metti l’avambraccio J4 sull’albero di J3 e inserisci la chiavetta J4.
5. Monta il polso J5 all’estremità di J4 con la vite M3 × 35.
6. Inserisci la flangia J6 in J5 e poi la chiavetta J6. Aggiungi la piastra utensile quando monti un effettore.

## Consigli per l’accoppiamento

- I giochi di accoppiamento (0.2 mm per lato) sono pensati per una P1S tipica.
- Se una chiavetta è troppo stretta, carteggiala. Se è lenta, aggiungi uno strato di nastro.
- Alcune superfici del robot vero sono molto inclinate, quindi le facce stampate sui supporti avranno dei segni.

## Rigenerare i file

I pezzi sono generati in Python (manifold3d e trimesh). Per rigenerare gli STL e il 3MF, il rapporto di controllo e le immagini di anteprima:

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## Licenza

La forma dei segmenti deriva dai modelli VS-050 di DENSO WAVE INCORPORATED (MIT e BSD 3-Clause), tramite denso_robot_ros2 e vs050_mujoco. Tutto il resto di questo repository è sotto licenza MIT. Vedi [LICENSE](LICENSE).

Questo è un modello fatto da un appassionato. Non è affiliato a DENSO né approvato da DENSO.
