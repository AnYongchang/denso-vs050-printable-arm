[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# Cánh tay robot để bàn DENSO VS-050 để in 3D

<img src="preview/printed_1to4.jpg" alt="Đã in và lắp ráp: bản 1:4" width="380">

Đã in và lắp ráp: bản 1:4 · [tệp của bản 1:4](mini_1to4/)

Mô hình tỉ lệ 1:2.5 của cánh tay robot sáu trục DENSO VS-050, có khớp cử động được, làm để in 3D. Hình dạng các khâu lấy từ mô hình 3D chính thức của VS-050, nên trông giống robot thật.

![VS-050 thật (trái) và mô hình in được (phải)](preview/compare_home_flange_down.png)

[Thêm ảnh xem trước](preview/)

**Bản nhỏ:** mô hình tỉ lệ 1:4 với bề mặt mịn nằm trong [`mini_1to4/`](mini_1to4/). Cao 167 mm khi mặt bích hướng xuống, tốn khoảng một phần tư lượng nhựa, vừa một bàn in và có hướng dẫn lắp ráp kèm hình.

## Thông số

- Tỉ lệ 1:2.5 của DENSO VS-050, hình dạng lấy từ mô hình VS-050 chính thức
- Cao 266 mm ở tư thế ban đầu với mặt bích hướng xuống (370 mm khi mọi khớp ở 0°)
- 6 khớp cử động: J1 ±170°, J2 ±120°, J3 từ −120° đến +150°, J4 ±270°, J5 từ −110° đến +115°, J6 ±360° (đã kiểm tra va chạm bằng phần mềm)
- Mọi chi tiết đều vừa bàn in 256 × 256 mm (thiết kế cho Bambu Lab P1S)
- Mặt bích mở rộng: Ø20 mm, 4 lỗ M3 (PCD 13 mm) và chốt định vị; tấm gá dụng cụ Ø40 mm tùy chọn có 8 lỗ (PCD 30 mm) và 4 lỗ (PCD 22 mm) để lắp đầu công tác của bạn

## Tệp

Tất cả chi tiết trong một tệp, hoặc mỗi chi tiết một tệp STL: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| Tệp | Chi tiết | SL | Đỡ |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | Đế | 1 | Có |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | Bệ xoay J1 | 1 | Có |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | Chốt khóa J1 | 1 | Không |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | Cánh tay trên J2 (in nằm nghiêng) | 1 | Có |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | Khuỷu J3 | 1 | Có |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | Cẳng tay J4 | 1 | Có |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | Chốt khóa J4 | 1 | Không |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | Cổ tay J5 | 1 | Có |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | Mặt bích J6 | 1 | Không |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | Chốt khóa J6 | 1 | Không |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | Tấm gá dụng cụ (tùy chọn) | 1 | Không |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | Nắp lỗ vít 16 mm (tùy chọn) | 2 | Không |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | Nắp lỗ vít 14 mm (tùy chọn) | 2 | Không |

## Ốc vít

- Bu lông M3 × 55 mm × 1 (J2), M3 × 45 mm × 1 (J3), M3 × 35 mm × 1 (J5)
- Đai ốc M3 có vòng nylon chống lỏng × 3
- Tùy chọn: vít tự ren M3 để cố định tấm gá

Siết bu lông J2, J3 và J5 đến khi tay bẻ được nhưng buông ra vẫn giữ nguyên tư thế.

## Cài đặt in

- PLA hoặc PETG, lớp 0.2 mm, 3 vách
- Đỡ dạng cây (tự động) cho đế và năm khâu tay, chỉ ở phía dưới chi tiết
- Đế: độ điền đầy 40–50 %, hoặc cố định xuống bàn. Khi duỗi tay ra, đế có thể bị lật
- Các chi tiết khác: độ điền đầy 15–20 %
- Mở tệp 3MF trong Bambu Studio và dùng Tự động sắp xếp. Cần khoảng 2 bàn in

## Lắp ráp

1. Đặt bệ xoay J1 lên trục của đế và luồn chốt khóa J1 từ bên hông.
2. Đặt cánh tay trên J2 vào giữa hai tai của J1, luồn bu lông M3 × 55 và siết đai ốc.
3. Lắp khuỷu J3 vào đầu J2 bằng bu lông M3 × 45.
4. Đặt cẳng tay J4 lên trục của J3 và cắm chốt khóa J4.
5. Lắp cổ tay J5 vào đầu J4 bằng bu lông M3 × 35.
6. Lắp mặt bích J6 vào J5 và cắm chốt khóa J6. Thêm tấm gá khi bạn lắp đầu công tác.

## Mẹo lắp ghép

- Khe hở lắp ghép (0.2 mm mỗi bên) được đặt theo độ chính xác thông thường của P1S.
- Nếu chốt khóa quá chặt, hãy chà nhám. Nếu quá lỏng, quấn thêm một lớp băng dính.
- Một số mặt của robot thật khá dốc, nên các mặt in trên đỡ sẽ để lại vết.

## Tạo lại các tệp

Các chi tiết được tạo bằng Python (manifold3d và trimesh). Để tạo lại tệp STL, 3MF, báo cáo kiểm tra và ảnh xem trước:

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## Giấy phép

Hình dạng các khâu được lấy từ mô hình VS-050 của DENSO WAVE INCORPORATED (MIT và BSD 3-Clause), qua denso_robot_ros2 và vs050_mujoco. Mọi nội dung khác trong kho này dùng giấy phép MIT. Xem [LICENSE](LICENSE).

Đây là mô hình do người hâm mộ làm. Không liên kết với DENSO và không được DENSO chứng nhận.
