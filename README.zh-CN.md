[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# DENSO VS-050 可打印桌面机械臂

<img src="preview/printed_1to4.jpg" alt="打印组装好的实物：1:4 小号版" width="380">

打印组装好的实物：1:4 小号版 · [1:4 小号版的文件](mini_1to4/README.zh-CN.md)

DENSO VS-050 六轴机械臂的 1:2.5 可动模型，用于 3D 打印。连杆外形取自官方 VS-050 三维模型，所以和真机长得一样。

![真实 VS-050（左）和打印模型（右）](preview/compare_home_flange_down.png)

[更多预览图](preview/)

**小号版：**1:4 表面光滑版在 [`mini_1to4/`](mini_1to4/README.zh-CN.md)。末端朝下高 167 mm，用料约为本版的 1/4，一盘就能打完，并附带图的组装说明。

## 参数

- DENSO VS-050 的 1:2.5 比例，外形取自官方 VS-050 模型
- 末端法兰朝下的初始姿态高 266 mm（所有关节为 0° 时高 370 mm）
- 6 个可动关节：J1 ±170°，J2 ±120°，J3 −120° 至 +150°，J4 ±270°，J5 −110° 至 +115°，J6 ±360°（已在软件中检查自碰撞）
- 每个零件都放得进 256 × 256 mm 的热床（按拓竹 P1S 设计）
- 可扩展法兰：Ø20 mm，4 个 M3 孔（PCD 13 mm）加定位销；可选 Ø40 mm 扩展板，带 8 孔（PCD 30 mm）和 4 孔（PCD 22 mm），用来装你自己的末端执行器

## 文件

全部零件合在一个文件里，或每个零件一个 STL: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| 文件 | 零件 | 数量 | 支撑 |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | 底座 | 1 | 要 |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | J1 旋转座 | 1 | 要 |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | J1 卡销 | 1 | 不要 |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | J2 大臂（侧躺打印） | 1 | 要 |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | J3 肘部 | 1 | 要 |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | J4 小臂 | 1 | 要 |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | J4 卡销 | 1 | 不要 |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | J5 腕部 | 1 | 要 |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | J6 法兰 | 1 | 不要 |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | J6 卡销 | 1 | 不要 |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | 扩展板（可选） | 1 | 不要 |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | 螺丝孔盖 16 mm（可选） | 2 | 不要 |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | 螺丝孔盖 14 mm（可选） | 2 | 不要 |

## 五金件

- M3 × 55 mm 螺丝 × 1（J2），M3 × 45 mm × 1（J3），M3 × 35 mm × 1（J5）
- M3 尼龙防松螺母 × 3
- 可选：M3 自攻螺丝，用来固定扩展板

J2、J3、J5 的螺丝拧到手能掰动、松手不掉为止。

## 打印设置

- PLA 或 PETG，0.2 mm 层高，3 层墙
- 底座和 5 节手臂用树状支撑（自动），只在零件下方加
- 底座填充 40–50%，或固定在桌上。手臂伸直时底座可能会翻
- 其他零件填充 15–20%
- 在 Bambu Studio 里打开 3MF，点“自动摆放”，大约需要 2 盘

## 组装

1. 把 J1 旋转座套到底座的轴上，从侧面插入 J1 卡销。
2. 把 J2 大臂放进 J1 的两耳之间，穿入 M3 × 55 螺丝，拧上防松螺母。
3. 用 M3 × 45 螺丝把 J3 肘部装到 J2 前端。
4. 把 J4 小臂套到 J3 的轴上，插入 J4 卡销。
5. 用 M3 × 35 螺丝把 J5 腕部装到 J4 前端。
6. 把 J6 法兰装进 J5，插入 J6 卡销。要接末端执行器时再装扩展板。

## 装配提示

- 配合间隙（单边 0.2 mm）按一般 P1S 的精度设定。
- 卡销太紧可以用砂纸磨一下，太松可以缠一层胶带。
- 真机有些面比较陡，打印时贴着支撑的面会留下痕迹。

## 重新生成文件

零件用 Python（manifold3d 和 trimesh）生成。重新生成 STL、3MF、检查报告和预览图：

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## 许可

连杆外形来自 DENSO WAVE INCORPORATED 的 VS-050 模型（MIT 和 BSD 3-Clause），经由 denso_robot_ros2 和 vs050_mujoco。本仓库其余内容采用 MIT 许可。详见 [LICENSE](LICENSE)。

这是个人制作的模型，与 DENSO 没有关联，也未获其认可。
