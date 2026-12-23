[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# DENSO VS-050 3Dプリント用デスクトップロボットアーム

<img src="preview/printed_1to4.jpg" alt="プリントして組み立てた実物：1:4 版" width="380">

プリントして組み立てた実物：1:4 版 · [1:4 版のファイル](mini_1to4/)

DENSO VS-050 6軸ロボットアームの 1:2.5 可動モデルです。3Dプリント用に作りました。リンクの形は公式の VS-050 3Dモデルから取っているので、実機と同じ見た目です。

![実機の VS-050（左）とプリント用モデル（右）](preview/compare_home_flange_down.png)

[その他のプレビュー画像](preview/)

**小型版：**表面をなめらかにした 1:4 モデルは [`mini_1to4/`](mini_1to4/) にあります。フランジ下向きで高さ 167 mm、材料は約 1/4、1 枚のプレートに収まり、図解付きの組み立て説明があります。

## 仕様

- DENSO VS-050 の 1:2.5 スケール。形状は公式 VS-050 モデルから取得
- フランジを下に向けた初期姿勢で高さ 266 mm（全関節 0° で 370 mm）
- 可動関節 6 軸：J1 ±170°、J2 ±120°、J3 −120°〜+150°、J4 ±270°、J5 −110°〜+115°、J6 ±360°（ソフトウェア上で自己干渉を確認済み）
- すべての部品が 256 × 256 mm のベッドに収まります（Bambu Lab P1S 向けに設計）
- 拡張フランジ：Ø20 mm、M3 穴 4 個（PCD 13 mm）と位置決めピン。オプションの Ø40 mm ツールプレートには 8 穴（PCD 30 mm）と 4 穴（PCD 22 mm）があり、自作のエンドエフェクタを取り付けられます

## ファイル

全部品を 1 つにまとめたファイル、または部品ごとの STL: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| ファイル | 部品 | 数量 | サポート |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | ベース | 1 | 必要 |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | J1 旋回台 | 1 | 必要 |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | J1 キー | 1 | 不要 |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | J2 上腕（横向きでプリント） | 1 | 必要 |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | J3 ひじ | 1 | 必要 |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | J4 前腕 | 1 | 必要 |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | J4 キー | 1 | 不要 |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | J5 手首 | 1 | 必要 |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | J6 フランジ | 1 | 不要 |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | J6 キー | 1 | 不要 |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | ツールプレート（オプション） | 1 | 不要 |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | ねじ穴キャップ 16 mm（オプション） | 2 | 不要 |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | ねじ穴キャップ 14 mm（オプション） | 2 | 不要 |

## 金具

- M3 × 55 mm ボルト × 1（J2）、M3 × 45 mm × 1（J3）、M3 × 35 mm × 1（J5）
- M3 ナイロンナット × 3
- オプション：ツールプレート固定用の M3 タッピンねじ

J2・J3・J5 のボルトは、手で動かせて手を離すと姿勢が保てる程度まで締めてください。

## プリント設定

- PLA または PETG、積層 0.2 mm、壁 3 層
- ベースと 5 つのアームリンクはツリーサポート（自動）。部品の下だけで十分です
- ベースはインフィル 40〜50%、または机に固定してください。アームを伸ばすとベースが倒れることがあります
- その他の部品はインフィル 15〜20%
- Bambu Studio で 3MF を開き「自動配置」を使ってください。約 2 プレート分です

## 組み立て

1. J1 旋回台をベースの軸に差し込み、横から J1 キーを入れます。
2. J2 上腕を J1 の 2 つの耳の間に入れ、M3 × 55 ボルトを通してナットを締めます。
3. M3 × 45 ボルトで J3 ひじを J2 の先端に取り付けます。
4. J4 前腕を J3 の軸に差し込み、J4 キーを入れます。
5. M3 × 35 ボルトで J5 手首を J4 の先端に取り付けます。
6. J6 フランジを J5 に入れ、J6 キーを差し込みます。エンドエフェクタを付けるときはツールプレートを追加します。

## 組み付けのコツ

- はめあいのすき間（片側 0.2 mm）は一般的な P1S の精度に合わせています。
- キーがきつい場合はやすりで削り、ゆるい場合はテープを 1 枚巻いてください。
- 実機には急な面があるため、サポートに接した面には跡が残ります。

## ファイルを作り直す

部品は Python（manifold3d と trimesh）で生成しています。STL・3MF・チェックレポート・プレビュー画像を作り直すには：

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## ライセンス

リンク形状は DENSO WAVE INCORPORATED の VS-050 モデル（MIT および BSD 3-Clause）を元にしています（denso_robot_ros2、vs050_mujoco 経由）。このリポジトリのその他の内容は MIT ライセンスです。詳しくは [LICENSE](LICENSE) をご覧ください。

これは個人が作ったモデルで、DENSO とは関係がなく、承認も受けていません。
