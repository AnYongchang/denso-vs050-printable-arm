[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# DENSO VS-050 可列印桌上型機械手臂

<img src="preview/printed_1to4.jpg" alt="列印組裝好的實物：1:4 小號版" width="380">

列印組裝好的實物：1:4 小號版 · [1:4 小號版的檔案](mini_1to4/)

DENSO VS-050 六軸機械手臂的 1:2.5 可動模型，供 3D 列印使用。連桿外形取自官方 VS-050 3D 模型，所以外觀和實機一樣。

![實際 VS-050（左）與列印模型（右）](preview/compare_home_flange_down.png)

[更多預覽圖](preview/)

**小號版：**1:4 表面光滑版在 [`mini_1to4/`](mini_1to4/)。末端朝下高 167 mm，用料約為本版的 1/4，一盤就能印完，並附有圖解組裝說明。

## 規格

- DENSO VS-050 的 1:2.5 比例，外形取自官方 VS-050 模型
- 末端法蘭朝下的初始姿勢高 266 mm（所有關節為 0° 時高 370 mm）
- 6 個可動關節：J1 ±170°、J2 ±120°、J3 −120° 至 +150°、J4 ±270°、J5 −110° 至 +115°、J6 ±360°（已在軟體中檢查自我碰撞）
- 每個零件都放得進 256 × 256 mm 的列印平台（依 Bambu Lab P1S 設計）
- 可擴充法蘭：Ø20 mm，4 個 M3 孔（PCD 13 mm）加定位銷；可選 Ø40 mm 擴充板，附 8 孔（PCD 30 mm）與 4 孔（PCD 22 mm），用來安裝你自己的末端執行器

## 檔案

所有零件合在一個檔案，或每個零件一個 STL: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| 檔案 | 零件 | 數量 | 支撐 |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | 底座 | 1 | 需要 |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | J1 旋轉座 | 1 | 需要 |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | J1 卡銷 | 1 | 不需要 |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | J2 大臂（側躺列印） | 1 | 需要 |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | J3 肘部 | 1 | 需要 |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | J4 小臂 | 1 | 需要 |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | J4 卡銷 | 1 | 不需要 |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | J5 腕部 | 1 | 需要 |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | J6 法蘭 | 1 | 不需要 |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | J6 卡銷 | 1 | 不需要 |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | 擴充板（選用） | 1 | 不需要 |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | 螺絲孔蓋 16 mm（選用） | 2 | 不需要 |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | 螺絲孔蓋 14 mm（選用） | 2 | 不需要 |

## 五金零件

- M3 × 55 mm 螺絲 × 1（J2）、M3 × 45 mm × 1（J3）、M3 × 35 mm × 1（J5）
- M3 尼龍防鬆螺帽 × 3
- 選用：M3 自攻螺絲，用來固定擴充板

J2、J3、J5 的螺絲鎖到手可以扳動、放手不會掉下來為止。

## 列印設定

- PLA 或 PETG，0.2 mm 層高，3 層牆
- 底座和 5 節手臂使用樹狀支撐（自動），只加在零件下方
- 底座填充 40–50%，或固定在桌上。手臂伸直時底座可能會翻倒
- 其他零件填充 15–20%
- 在 Bambu Studio 開啟 3MF，按「自動擺放」，大約需要 2 盤

## 組裝

1. 把 J1 旋轉座套到底座的軸上，從側面插入 J1 卡銷。
2. 把 J2 大臂放進 J1 的兩耳之間，穿入 M3 × 55 螺絲並鎖上防鬆螺帽。
3. 用 M3 × 45 螺絲把 J3 肘部裝到 J2 前端。
4. 把 J4 小臂套到 J3 的軸上，插入 J4 卡銷。
5. 用 M3 × 35 螺絲把 J5 腕部裝到 J4 前端。
6. 把 J6 法蘭裝進 J5，插入 J6 卡銷。要安裝末端執行器時再裝擴充板。

## 組裝提示

- 配合間隙（單邊 0.2 mm）依一般 P1S 的精度設定。
- 卡銷太緊可以用砂紙磨一下，太鬆可以纏一層膠帶。
- 實機有些面比較陡，列印時貼著支撐的面會留下痕跡。

## 重新產生檔案

零件以 Python（manifold3d 與 trimesh）產生。重新產生 STL、3MF、檢查報告與預覽圖：

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## 授權

連桿外形來自 DENSO WAVE INCORPORATED 的 VS-050 模型（MIT 與 BSD 3-Clause），經由 denso_robot_ros2 和 vs050_mujoco。本儲存庫其餘內容採用 MIT 授權。詳見 [LICENSE](LICENSE)。

這是個人製作的模型，與 DENSO 無關，也未獲其認可。
