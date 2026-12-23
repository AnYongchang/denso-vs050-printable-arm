[English](README.md) | [简体中文](README.zh-CN.md)

# DENSO VS-050 可打印桌面机械臂：1:4 小号光滑版

<img src="../preview/printed_1to4.jpg" alt="打印组装好的实物" width="380">

打印组装好的实物

这是[仓库根目录](../README.zh-CN.md) 1:2.5 模型的小号版。关节结构和活动范围一样，用料约为原来的 1/4，表面磨圆了，不再是原始低面数模型那种一块块的平面。

![真实 VS-050（左）和 1:4 模型（右）](preview/compare_home_flange_down.png)

| | 1:2.5（根目录） | 1:4（本文件夹） |
|---|---|---|
| 末端朝下姿态高度 | 266 mm | 167 mm |
| 全部关节 0° 时高度 | 370 mm | 231 mm |
| 实体体积 | 985 cm³ | 238 cm³ |
| 256 mm 热床需要几盘 | 约 2 盘 | 1 盘 |

更多图：[`preview/size_old_vs_new.png`](preview/size_old_vs_new.png)（新旧同比例）、[`preview/surface_before_after.png`](preview/surface_before_after.png)（磨圆前后）、[`preview/`](preview/)

## 带图的组装说明

[`assembly_guide/assembly_guide_zh.pdf`](assembly_guide/assembly_guide_zh.pdf)：每步一张分解图，标了零件编号、插入方向和螺丝规格，另有一页讲卡销怎么卡住。

![卡销原理](assembly_guide/01_how_the_keys_work.png)

三个 U 形卡销（03、07、10）不用螺丝。它们从侧面推进关节的扁槽，夹住轴上的一圈细颈。轴头比 U 口宽，所以关节拔不出来；U 口比细颈稍松，所以关节照样能转。拆的时候捏住露在外面的那截往外拉。

## 关节范围

J1 ±170°，J2 ±120°，J3 −120° 至 +150°，J4 ±270°，J5 −110° 至 +115°，J6 ±360°（已在软件中检查自碰撞，和 1:2.5 版一样）。

## 文件

全部零件合在一个文件里，或每个零件一个 STL：[`VS050_mini_1to4_all_parts.3mf`](VS050_mini_1to4_all_parts.3mf)、[`stl/`](stl/)

| 文件 | 零件 | 数量 | 支撑 |
|---|---|---|---|
| `01_base.stl` | 底座 | 1 | 要 |
| `02_J1_turret.stl` | J1 旋转座 | 1 | 要 |
| `03_J1_key.stl` | J1 卡销 | 1 | 不要 |
| `04_J2_upper_arm.stl` | J2 大臂（侧躺打印） | 1 | 要 |
| `05_J3_elbow.stl` | J3 肘部 | 1 | 要 |
| `06_J4_forearm.stl` | J4 小臂 | 1 | 要 |
| `07_J4_key.stl` | J4 卡销 | 1 | 不要 |
| `08_J5_wrist.stl` | J5 腕部 | 1 | 要 |
| `09_J6_flange.stl` | J6 法兰 | 1 | 不要 |
| `10_J6_key.stl` | J6 卡销 | 1 | 不要 |
| `11_tool_plate_optional.stl` | 扩展板（可选） | 1 | 不要 |
| `12_hole_cap_10mm_optional_x2.stl` | 螺丝孔盖 10 mm（可选） | 2 | 不要 |
| `13_hole_cap_8.75mm_optional_x2.stl` | 螺丝孔盖 8.75 mm（可选） | 2 | 不要 |

所有 STL 都是封闭的单一实体，全部零件一盘放得下（拓竹 P1S，256 × 256 mm）。

## 五金件

- J2：M3 × 40 内六角螺丝 + M3 尼龙防松螺母
- J3：M3 × 35 内六角螺丝 + M3 尼龙防松螺母
- J5：M2 × 16 内六角螺丝 + M2 尼龙防松螺母。螺丝头藏在 J5 腕部里面，从 J4 一侧的大孔放进去。
- 可选：M2 自攻螺丝固定扩展板。法兰 Ø13 mm，4 孔 PCD 8 mm 加定位销；扩展板 Ø26 mm，外圈 8 孔 PCD 20 mm、内圈 4 孔 PCD 14.4 mm，留给你的末端执行器。

J2、J3、J5 的螺丝拧到手能掰动、松手不掉为止。

## 打印设置

- PLA 或 PETG，0.2 mm 层高（想更细腻用 0.12–0.16 mm），3 层墙，0.4 mm 喷嘴
- 底座和各节手臂用树状支撑（自动）
- 02、05、06、08 贴床面积小，建议开 brim（帽檐）
- 底座填充 40–50%，或用双面胶固定在桌上；其他零件 15–20%

## 组装

1. 把 02 J1 旋转座套到 01 底座的轴上，从侧面插入 03 卡销。
2. 把 04 J2 大臂放进 J1 两耳之间，穿入 M3 × 40 螺丝，拧上防松螺母。
3. 用 M3 × 35 螺丝和防松螺母把 05 J3 肘部装到 J2 前端。
4. 把 06 J4 小臂套到 J3 的轴上，插入 07 卡销。
5. 把 08 J5 腕部装进 J4 前端，M2 × 16 从大孔一侧穿入，另一侧拧 M2 防松螺母。
6. 把 09 J6 法兰装进 J5，插入 10 卡销。要接末端执行器时再装 11 扩展板。

## 装配提示

- 配合间隙单边 0.2 mm。卡销太紧可以用砂纸磨一下，太松可以缠一层胶带。
- M2 × 16 螺丝尾端会露出约 0.5 mm。
- [`assembly_check.json`](assembly_check.json) 列出了每个零件和螺丝的装入路径检查结果，[`check_report.json`](check_report.json) 列出了每个零件的尺寸、体积和是否封闭。

## 重新生成文件

手臂外形由 [`../third_party/denso_vs050`](../third_party/denso_vs050) 里同一套 DENSO 模型磨圆得到（栅格化、符号距离场、高斯模糊、Marching Cubes），再用 manifold3d 切出关节结构。在本文件夹里运行：

```bash
pip install -r requirements.txt
python scripts/export3.py   # STL、3MF、整机模型、check_report.json
python scripts/asm.py       # assembly_check.json
python scripts/render3.py   # preview/
python scripts/guide.py     # assembly_guide/（需要文泉驿正黑字体）
```

许可和来源见[仓库根目录](../README.zh-CN.md#许可)。
