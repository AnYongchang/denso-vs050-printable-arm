[English](README.md) | [简体中文](README.zh-CN.md)

# DENSO VS-050 printable desk arm, small smooth version (1:4)

<img src="../preview/printed_1to4.jpg" alt="Printed and assembled" width="380">

Printed and assembled

A smaller, smoother version of the 1:2.5 model in the [repository root](../README.md). Same joints and joint ranges, about a quarter of the plastic, and rounded surfaces instead of the flat facets of the original low-poly meshes.

![Real VS-050 (left) and the 1:4 model (right)](preview/compare_home_flange_down.png)

| | 1:2.5 (root) | 1:4 (this folder) |
|---|---|---|
| Height, flange down | 266 mm | 167 mm |
| Height, all joints 0° | 370 mm | 231 mm |
| Plastic volume | 985 cm³ | 238 cm³ |
| Plates on a 256 mm bed | about 2 | 1 |

More pictures: [`preview/size_old_vs_new.png`](preview/size_old_vs_new.png), [`preview/surface_before_after.png`](preview/surface_before_after.png), [`preview/`](preview/)

## Assembly guide with pictures

[`assembly_guide/assembly_guide_zh.pdf`](assembly_guide/assembly_guide_zh.pdf) has one exploded view per step, the part numbers, which way each part goes in, and the screw sizes. The text in the pictures is in Chinese; the steps below say the same in English.

![How the keys work](assembly_guide/01_how_the_keys_work.png)

The three U-shaped keys (03, 07, 10) need no screws. Each one slides into a flat slot in the side of the joint and grips a narrow neck on the shaft. The shaft head is wider than the U opening, so the joint can't come off, and the U is slightly looser than the neck, so the joint still turns. To take a key out, pull the tab that sticks out.

## Joint ranges

J1 ±170°, J2 ±120°, J3 −120° to +150°, J4 ±270°, J5 −110° to +115°, J6 ±360° (checked for self-collision in software, same as the 1:2.5 model).

## Files

All parts in one file, or one STL per part: [`VS050_mini_1to4_all_parts.3mf`](VS050_mini_1to4_all_parts.3mf), [`stl/`](stl/)

| File | Part | Qty | Supports |
|---|---|---|---|
| `01_base.stl` | Base | 1 | yes |
| `02_J1_turret.stl` | J1 turret | 1 | yes |
| `03_J1_key.stl` | J1 key | 1 | no |
| `04_J2_upper_arm.stl` | J2 upper arm (printed on its side) | 1 | yes |
| `05_J3_elbow.stl` | J3 elbow | 1 | yes |
| `06_J4_forearm.stl` | J4 forearm | 1 | yes |
| `07_J4_key.stl` | J4 key | 1 | no |
| `08_J5_wrist.stl` | J5 wrist | 1 | yes |
| `09_J6_flange.stl` | J6 flange | 1 | no |
| `10_J6_key.stl` | J6 key | 1 | no |
| `11_tool_plate_optional.stl` | Tool plate (optional) | 1 | no |
| `12_hole_cap_10mm_optional_x2.stl` | Screw hole cap 10 mm (optional) | 2 | no |
| `13_hole_cap_8.75mm_optional_x2.stl` | Screw hole cap 8.75 mm (optional) | 2 | no |

Every STL is a closed single solid, and all parts fit on one 256 × 256 mm plate (Bambu Lab P1S).

## Hardware

- J2: M3 × 40 mm socket head screw + M3 nylon lock nut
- J3: M3 × 35 mm socket head screw + M3 nylon lock nut
- J5: M2 × 16 mm socket head screw + M2 nylon lock nut. The screw head sits inside the J5 wrist; it goes in through the large hole on one side of J4.
- Optional: M2 self-tapping screws for the tool plate. Flange: Ø13 mm, 4 holes on PCD 8 mm plus a locating pin. Tool plate: Ø26 mm, 8 holes on PCD 20 mm and 4 holes on PCD 14.4 mm for your end effector.

Tighten the J2, J3 and J5 screws until the joint moves by hand but holds its position.

## Print settings

- PLA or PETG, 0.2 mm layers (0.12–0.16 mm for a finer surface), 3 walls, 0.4 mm nozzle
- Tree supports (auto) for the base and arm links
- Use a brim on 02, 05, 06 and 08; their contact with the bed is small
- Base infill 40–50%, or stick it to the desk; other parts 15–20%

## Assembly

1. Push the 02 J1 turret onto the shaft of the 01 base and slide in the 03 key from the side.
2. Put the 04 J2 upper arm between the two lugs of J1, push the M3 × 40 screw through, and add the lock nut.
3. Fit the 05 J3 elbow into the end of J2 with the M3 × 35 screw and lock nut.
4. Push the 06 J4 forearm onto the J3 shaft and slide in the 07 key.
5. Fit the 08 J5 wrist into the end of J4. The M2 × 16 screw goes in from the large-hole side, and the M2 lock nut goes on the other side.
6. Push the 09 J6 flange into J5 and slide in the 10 key. Add the 11 tool plate when you mount an end effector.

## Fit tips

- Clearance is 0.2 mm per side. Sand a key that is too tight, or add a layer of tape to one that is too loose.
- The tip of the M2 × 16 screw stands out about 0.5 mm.
- [`assembly_check.json`](assembly_check.json) lists the checked insertion paths for every part and screw; [`check_report.json`](check_report.json) lists size, volume and watertightness per part.

## Rebuild the files

The links are smoothed from the same DENSO meshes in [`../third_party/denso_vs050`](../third_party/denso_vs050) (rasterize, signed distance, Gaussian blur, marching cubes), then the joints are cut with manifold3d. From this folder:

```bash
pip install -r requirements.txt
python scripts/export3.py   # STL, 3MF, assemblies, check_report.json
python scripts/asm.py       # assembly_check.json
python scripts/render3.py   # preview/
python scripts/guide.py     # assembly_guide/ (needs the WenQuanYi Zen Hei font)
```

License and credits: see the [repository root](../README.md#license).
