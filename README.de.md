[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# DENSO VS-050 Roboterarm für den Schreibtisch zum Drucken

<img src="preview/printed_1to4.jpg" alt="Gedruckt und montiert: die 1:4-Version" width="380">

Gedruckt und montiert: die 1:4-Version · [Dateien der 1:4-Version](mini_1to4/)

Ein Modell des Sechsachs-Roboterarms DENSO VS-050 im Maßstab 1:2.5 mit beweglichen Gelenken, gemacht für den 3D-Druck. Die Form der Glieder stammt aus den offiziellen 3D-Modellen des VS-050, deshalb sieht es aus wie der echte Arm.

![Echter VS-050 (links) und das druckbare Modell (rechts)](preview/compare_home_flange_down.png)

[Weitere Vorschaubilder](preview/)

**Kleine Version:** Ein 1:4-Modell mit glatten Oberflächen liegt in [`mini_1to4/`](mini_1to4/). Es ist mit Flansch nach unten 167 mm hoch, braucht etwa ein Viertel des Materials, passt auf eine Druckplatte und hat eine bebilderte Montageanleitung.

## Eckdaten

- Maßstab 1:2.5 des DENSO VS-050, Formen aus den offiziellen VS-050-Modellen
- 266 mm hoch in der Grundstellung mit dem Flansch nach unten (370 mm mit allen Gelenken auf 0°)
- 6 bewegliche Gelenke: J1 ±170°, J2 ±120°, J3 −120° bis +150°, J4 ±270°, J5 −110° bis +115°, J6 ±360° (Eigenkollision per Software geprüft)
- Jedes Teil passt auf ein Druckbett von 256 × 256 mm (für den Bambu Lab P1S ausgelegt)
- Erweiterbarer Flansch: Ø20 mm mit 4 M3-Bohrungen (Lochkreis 13 mm) und Passstift; optionale Werkzeugplatte Ø40 mm mit 8 Bohrungen (Lochkreis 30 mm) und 4 Bohrungen (Lochkreis 22 mm) für einen eigenen Endeffektor

## Dateien

Alle Teile in einer Datei oder ein STL pro Teil: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| Datei | Teil | Anz. | Stützen |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | Sockel | 1 | Ja |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | J1-Drehteil | 1 | Ja |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | J1-Keil | 1 | Nein |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | J2-Oberarm (liegend auf der Seite drucken) | 1 | Ja |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | J3-Ellbogen | 1 | Ja |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | J4-Unterarm | 1 | Ja |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | J4-Keil | 1 | Nein |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | J5-Handgelenk | 1 | Ja |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | J6-Flansch | 1 | Nein |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | J6-Keil | 1 | Nein |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | Werkzeugplatte (optional) | 1 | Nein |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | Schraubenabdeckung 16 mm (optional) | 2 | Nein |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | Schraubenabdeckung 14 mm (optional) | 2 | Nein |

## Schrauben und Muttern

- Schraube M3 × 55 mm × 1 (J2), M3 × 45 mm × 1 (J3), M3 × 35 mm × 1 (J5)
- M3-Sicherungsmutter mit Nyloneinsatz × 3
- Optional: M3-Blechschrauben zum Befestigen der Werkzeugplatte

Zieh die Schrauben an J2, J3 und J5 so fest, dass sich der Arm von Hand bewegen lässt, aber seine Stellung hält.

## Druckeinstellungen

- PLA oder PETG, 0.2 mm Schichthöhe, 3 Wände
- Baumstützen (automatisch) für den Sockel und die fünf Armglieder, nur unter dem Teil
- Sockel: 40–50 % Füllung, oder am Tisch befestigen. Mit ausgestrecktem Arm kann der Sockel kippen
- Übrige Teile: 15–20 % Füllung
- Öffne die 3MF in Bambu Studio und nutze die automatische Anordnung. Es werden etwa 2 Platten gebraucht

## Zusammenbau

1. Setze das J1-Drehteil auf die Achse des Sockels und schiebe den J1-Keil von der Seite ein.
2. Setze den J2-Oberarm zwischen die Laschen von J1, stecke die Schraube M3 × 55 durch und zieh eine Sicherungsmutter an.
3. Setze den J3-Ellbogen mit der Schraube M3 × 45 an das Ende von J2.
4. Setze den J4-Unterarm auf die Achse von J3 und stecke den J4-Keil ein.
5. Setze das J5-Handgelenk mit der Schraube M3 × 35 an das Ende von J4.
6. Setze den J6-Flansch in J5 und stecke den J6-Keil ein. Die Werkzeugplatte kommt dazu, wenn du einen Endeffektor anbaust.

## Tipps zur Passung

- Das Spiel der Passungen (0.2 mm pro Seite) ist auf einen üblichen P1S ausgelegt.
- Ist ein Keil zu stramm, schleif ihn ab. Ist er zu locker, wickle eine Lage Klebeband darum.
- Manche Flächen des echten Arms sind steil, deshalb zeigen Flächen auf Stützen Spuren.

## Dateien neu erzeugen

Die Teile werden mit Python (manifold3d und trimesh) erzeugt. So erzeugst du STL und 3MF, den Prüfbericht und die Vorschaubilder neu:

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## Lizenz

Die Form der Glieder ist von den VS-050-Modellen der DENSO WAVE INCORPORATED abgeleitet (MIT und BSD 3-Clause), über denso_robot_ros2 und vs050_mujoco. Alles andere in diesem Repository steht unter der MIT-Lizenz. Siehe [LICENSE](LICENSE).

Dies ist ein Fan-Modell. Es steht in keiner Verbindung zu DENSO und wird von DENSO nicht unterstützt.
