[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# DENSO VS-050 3D 프린팅용 데스크 로봇 팔

<img src="preview/printed_1to4.jpg" alt="출력해서 조립한 실물: 1:4 버전" width="380">

출력해서 조립한 실물: 1:4 버전 · [1:4 버전 파일](mini_1to4/)

DENSO VS-050 6축 로봇 팔의 1:2.5 가동 모델로, 3D 프린팅용으로 만들었습니다. 링크 모양은 공식 VS-050 3D 모델에서 가져와 실제 로봇과 똑같이 생겼습니다.

![실제 VS-050(왼쪽)과 프린팅 모델(오른쪽)](preview/compare_home_flange_down.png)

[더 많은 미리보기 이미지](preview/)

**소형 버전:** 표면을 매끄럽게 다듬은 1:4 모델은 [`mini_1to4/`](mini_1to4/)에 있습니다. 플랜지가 아래를 향한 자세에서 높이 167 mm, 재료는 약 1/4이며, 출력판 한 장에 모두 들어가고, 그림이 있는 조립 설명서가 포함되어 있습니다.

## 사양

- DENSO VS-050의 1:2.5 축척, 모양은 공식 VS-050 모델에서 가져옴
- 플랜지가 아래를 향한 기본 자세에서 높이 266 mm(모든 관절 0°일 때 370 mm)
- 가동 관절 6개: J1 ±170°, J2 ±120°, J3 −120°~+150°, J4 ±270°, J5 −110°~+115°, J6 ±360°(소프트웨어로 자기 충돌 확인)
- 모든 부품이 256 × 256 mm 베드에 들어갑니다(Bambu Lab P1S 기준 설계)
- 확장형 플랜지: Ø20 mm, M3 구멍 4개(PCD 13 mm)와 위치 핀. 선택 사항인 Ø40 mm 툴 플레이트에는 8개 구멍(PCD 30 mm)과 4개 구멍(PCD 22 mm)이 있어 직접 만든 엔드 이펙터를 달 수 있습니다

## 파일

모든 부품을 담은 파일 하나, 또는 부품별 STL: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| 파일 | 부품 | 수량 | 서포트 |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | 베이스 | 1 | 필요 |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | J1 회전대 | 1 | 필요 |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | J1 키 | 1 | 불필요 |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | J2 상완(옆으로 눕혀 프린트) | 1 | 필요 |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | J3 팔꿈치 | 1 | 필요 |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | J4 전완 | 1 | 필요 |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | J4 키 | 1 | 불필요 |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | J5 손목 | 1 | 필요 |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | J6 플랜지 | 1 | 불필요 |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | J6 키 | 1 | 불필요 |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | 툴 플레이트(선택) | 1 | 불필요 |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | 나사 구멍 캡 16 mm(선택) | 2 | 불필요 |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | 나사 구멍 캡 14 mm(선택) | 2 | 불필요 |

## 하드웨어

- M3 × 55 mm 볼트 × 1(J2), M3 × 45 mm × 1(J3), M3 × 35 mm × 1(J5)
- M3 나일론 풀림 방지 너트 × 3
- 선택: 툴 플레이트 고정용 M3 셀프 태핑 나사

J2, J3, J5 볼트는 손으로 움직일 수 있고 손을 떼면 자세가 유지될 정도로 조이세요.

## 프린트 설정

- PLA 또는 PETG, 레이어 0.2 mm, 벽 3겹
- 베이스와 팔 링크 5개는 트리 서포트(자동), 부품 아래에만 필요
- 베이스는 인필 40–50%로 하거나 책상에 고정하세요. 팔을 쭉 펴면 베이스가 넘어질 수 있습니다
- 나머지 부품은 인필 15–20%
- Bambu Studio에서 3MF를 열고 자동 배치를 사용하세요. 약 2개 플레이트가 필요합니다

## 조립

1. J1 회전대를 베이스 축에 끼우고 옆에서 J1 키를 밀어 넣습니다.
2. J2 상완을 J1의 두 귀 사이에 넣고 M3 × 55 볼트를 끼운 뒤 너트를 조입니다.
3. M3 × 45 볼트로 J3 팔꿈치를 J2 끝에 끼웁니다.
4. J4 전완을 J3 축에 끼우고 J4 키를 넣습니다.
5. M3 × 35 볼트로 J5 손목을 J4 끝에 끼웁니다.
6. J6 플랜지를 J5에 넣고 J6 키를 끼웁니다. 엔드 이펙터를 달 때 툴 플레이트를 추가하세요.

## 조립 팁

- 끼움 간격(한쪽 0.2 mm)은 일반적인 P1S 정밀도에 맞췄습니다.
- 키가 너무 빡빡하면 사포로 갈고, 헐거우면 테이프를 한 겹 감으세요.
- 실제 로봇에 경사가 심한 면이 있어 서포트에 닿은 면에는 자국이 남습니다.

## 파일 다시 만들기

부품은 Python(manifold3d, trimesh)으로 생성합니다. STL, 3MF, 검사 보고서, 미리보기 이미지를 다시 만들려면:

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## 라이선스

링크 모양은 DENSO WAVE INCORPORATED의 VS-050 모델(MIT 및 BSD 3-Clause)을 바탕으로 했습니다(denso_robot_ros2, vs050_mujoco 경유). 이 저장소의 나머지 내용은 MIT 라이선스입니다. 자세한 내용은 [LICENSE](LICENSE)를 보세요.

개인이 만든 모델이며 DENSO와 관련이 없고 DENSO의 승인을 받지 않았습니다.
