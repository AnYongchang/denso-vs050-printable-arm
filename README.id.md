[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# Lengan Robot Meja DENSO VS-050 untuk Dicetak 3D

<img src="preview/printed_1to4.jpg" alt="Sudah dicetak dan dirakit: versi 1:4" width="380">

Sudah dicetak dan dirakit: versi 1:4 · [berkas versi 1:4](mini_1to4/)

Model skala 1:2.5 dari lengan robot enam sumbu DENSO VS-050 dengan sendi yang bisa digerakkan, dibuat untuk cetak 3D. Bentuk tiap ruas diambil dari model 3D resmi VS-050, jadi tampilannya sama dengan robot aslinya.

![VS-050 asli (kiri) dan model yang bisa dicetak (kanan)](preview/compare_home_flange_down.png)

[Gambar pratinjau lainnya](preview/)

**Versi kecil:** model skala 1:4 dengan permukaan halus ada di [`mini_1to4/`](mini_1to4/). Tingginya 167 mm dengan flensa menghadap ke bawah, memakai sekitar seperempat plastik, muat di satu pelat cetak, dan dilengkapi panduan perakitan bergambar.

## Spesifikasi

- Skala 1:2.5 dari DENSO VS-050, bentuk diambil dari model resmi VS-050
- Tinggi 266 mm pada pose awal dengan flensa menghadap ke bawah (370 mm saat semua sendi di 0°)
- 6 sendi bergerak: J1 ±170°, J2 ±120°, J3 −120° sampai +150°, J4 ±270°, J5 −110° sampai +115°, J6 ±360° (tabrakan sendiri sudah dicek dengan perangkat lunak)
- Semua bagian muat di bed 256 × 256 mm (dirancang untuk Bambu Lab P1S)
- Flensa yang bisa dikembangkan: Ø20 mm dengan 4 lubang M3 (PCD 13 mm) dan pin penentu posisi; pelat alat Ø40 mm opsional dengan 8 lubang (PCD 30 mm) dan 4 lubang (PCD 22 mm) untuk end effector buatan Anda

## Berkas

Semua bagian dalam satu berkas, atau satu STL per bagian: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| Berkas | Bagian | Jml | Penyangga |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | Dasar | 1 | Ya |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | Putaran J1 | 1 | Ya |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | Pasak J1 | 1 | Tidak |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | Lengan atas J2 (cetak dengan posisi rebah menyamping) | 1 | Ya |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | Siku J3 | 1 | Ya |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | Lengan bawah J4 | 1 | Ya |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | Pasak J4 | 1 | Tidak |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | Pergelangan J5 | 1 | Ya |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | Flensa J6 | 1 | Tidak |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | Pasak J6 | 1 | Tidak |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | Pelat alat (opsional) | 1 | Tidak |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | Tutup lubang baut 16 mm (opsional) | 2 | Tidak |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | Tutup lubang baut 14 mm (opsional) | 2 | Tidak |

## Baut dan mur

- Baut M3 × 55 mm × 1 (J2), M3 × 45 mm × 1 (J3), M3 × 35 mm × 1 (J5)
- Mur pengunci nilon M3 × 3
- Opsional: sekrup tap M3 untuk memasang pelat alat

Kencangkan baut J2, J3 dan J5 sampai lengan bisa digerakkan dengan tangan tetapi tetap diam di posisinya saat dilepas.

## Pengaturan cetak

- PLA atau PETG, lapisan 0.2 mm, 3 dinding
- Penyangga pohon (otomatis) untuk dasar dan kelima ruas lengan, hanya di bawah bagian
- Dasar: infill 40–50 %, atau tempelkan ke meja. Dasar bisa terguling saat lengan direntangkan
- Bagian lain: infill 15–20 %
- Buka 3MF di Bambu Studio lalu pakai Atur otomatis. Butuh sekitar 2 pelat

## Perakitan

1. Pasang putaran J1 pada poros dasar, lalu sisipkan pasak J1 dari samping.
2. Letakkan lengan atas J2 di antara kedua telinga J1, masukkan baut M3 × 55 dan kencangkan mur pengunci.
3. Pasang siku J3 di ujung J2 dengan baut M3 × 45.
4. Pasang lengan bawah J4 pada poros J3 lalu masukkan pasak J4.
5. Pasang pergelangan J5 di ujung J4 dengan baut M3 × 35.
6. Masukkan flensa J6 ke J5 lalu pasang pasak J6. Tambahkan pelat alat saat Anda memasang end effector.

## Tips pemasangan

- Kelonggaran pasangan (0.2 mm per sisi) disesuaikan dengan P1S pada umumnya.
- Jika pasak terlalu sesak, amplas sedikit. Jika terlalu longgar, lilitkan satu lapis selotip.
- Beberapa permukaan robot asli cukup curam, jadi permukaan yang dicetak di atas penyangga akan berbekas.

## Membuat ulang berkas

Bagian-bagian dibuat dengan Python (manifold3d dan trimesh). Untuk membuat ulang berkas STL dan 3MF, laporan pemeriksaan, dan gambar pratinjau:

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## Lisensi

Bentuk ruas diturunkan dari model VS-050 milik DENSO WAVE INCORPORATED (MIT dan BSD 3-Clause), melalui denso_robot_ros2 dan vs050_mujoco. Semua isi lain di repositori ini berlisensi MIT. Lihat [LICENSE](LICENSE).

Ini model buatan penggemar. Tidak berafiliasi dengan DENSO dan tidak didukung oleh DENSO.
