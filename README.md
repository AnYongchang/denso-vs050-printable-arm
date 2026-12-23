[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# DENSO VS-050 Printable Desk Robot Arm

<img src="preview/printed_1to4.jpg" alt="Printed and assembled: the 1:4 version" width="380">

Printed and assembled: the 1:4 version · [1:4 version files](mini_1to4/)

A 1:2.5 scale model of the DENSO VS-050 six-axis robot arm with movable joints, made for 3D printing. The link shapes come from the official VS-050 3D meshes, so it looks like the real arm.

![Real VS-050 (left) and the printable model (right)](preview/compare_home_flange_down.png)

[More preview images](preview/)

**Smaller version:** a 1:4 model with smooth surfaces is in [`mini_1to4/`](mini_1to4/). It stands 167 mm tall with the flange down, uses about a quarter of the plastic, fits on one print plate, and comes with an illustrated assembly guide.

## Specs

- Scale 1:2.5 of the DENSO VS-050, with shapes taken from the official VS-050 meshes
- 266 mm tall in the home pose with the flange pointing down (370 mm with all joints at 0°)
- 6 movable joints: J1 ±170°, J2 ±120°, J3 −120° to +150°, J4 ±270°, J5 −110° to +115°, J6 ±360° (checked for self-collision in software)
- Every part fits a 256 × 256 mm bed (made for the Bambu Lab P1S)
- Extendable flange: Ø20 mm with 4 × M3 holes (PCD 13 mm) and a locating pin; optional Ø40 mm tool plate with 8 holes (PCD 30 mm) and 4 holes (PCD 22 mm) for your own end effector

## Files

All parts in one file, or one STL per part: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| File | Part | Qty | Supports |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | Base | 1 | Yes |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | J1 turret | 1 | Yes |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | J1 key | 1 | No |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | J2 upper arm (print lying on its side) | 1 | Yes |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | J3 elbow | 1 | Yes |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | J4 forearm | 1 | Yes |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | J4 key | 1 | No |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | J5 wrist | 1 | Yes |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | J6 flange | 1 | No |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | J6 key | 1 | No |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | Tool plate (optional) | 1 | No |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | Hole cap 16 mm (optional) | 2 | No |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | Hole cap 14 mm (optional) | 2 | No |

## Hardware

- M3 × 55 mm bolt × 1 (J2), M3 × 45 mm × 1 (J3), M3 × 35 mm × 1 (J5)
- M3 nylon-insert lock nut × 3
- Optional: M3 self-tapping screws to fix the tool plate

Tighten the J2, J3 and J5 bolts until the arm moves by hand but holds its pose.

## Print settings

- PLA or PETG, 0.2 mm layers, 3 walls
- Tree supports (auto) for the base and the five arm links, only under the part
- Base: 40–50 % infill, or fix it to the desk. The base can tip when the arm is stretched out
- Other parts: 15–20 % infill
- Open the 3MF in Bambu Studio and use Auto-arrange. It needs about 2 plates

## Assembly

1. Put the J1 turret on the base shaft and slide the J1 key in from the side.
2. Place the J2 upper arm between the J1 lugs, insert the M3 × 55 bolt and tighten a lock nut.
3. Fit the J3 elbow into the end of J2 with the M3 × 45 bolt.
4. Put the J4 forearm on the J3 shaft and insert the J4 key.
5. Fit the J5 wrist into the end of J4 with the M3 × 35 bolt.
6. Put the J6 flange into J5 and insert the J6 key. Add the tool plate when you attach an end effector.

## Fit tips

- Fit clearances (0.2 mm per side) are set for a typical P1S.
- If a key is too tight, sand it. If it is too loose, add a layer of tape.
- Some surfaces of the real arm are steep, so faces printed on supports will show marks.

## Rebuild the files

The parts are generated with Python (manifold3d and trimesh). To rebuild the STL and 3MF files, the check report and the preview images:

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## License

The link shapes are derived from the DENSO VS-050 meshes by DENSO WAVE INCORPORATED (MIT and BSD 3-Clause), via denso_robot_ros2 and vs050_mujoco. Everything else in this repository is under the MIT License. See [LICENSE](LICENSE).

This is a fan-made model. It is not affiliated with or endorsed by DENSO.
