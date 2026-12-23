[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# Yazdırılabilir DENSO VS-050 Masaüstü Robot Kol

<img src="preview/printed_1to4.jpg" alt="Basılmış ve monte edilmiş: 1:4 sürüm" width="380">

Basılmış ve monte edilmiş: 1:4 sürüm · [1:4 sürümün dosyaları](mini_1to4/)

DENSO VS-050 altı eksenli robot kolunun hareketli eklemli, 3D baskı için yapılmış 1:2.5 ölçekli modeli. Uzuv şekilleri resmi VS-050 3D modellerinden alındı, bu yüzden gerçek kola benziyor.

![Gerçek VS-050 (solda) ve yazdırılabilir model (sağda)](preview/compare_home_flange_down.png)

[Daha fazla önizleme görseli](preview/)

**Küçük sürüm:** Yüzeyleri pürüzsüz 1:4 model [`mini_1to4/`](mini_1to4/) klasöründe. Flanş aşağıdayken 167 mm yüksekliğinde, yaklaşık dörtte bir malzeme kullanır, tek baskı tablasına sığar ve resimli bir montaj kılavuzu içerir.

## Özellikler

- DENSO VS-050’nin 1:2.5 ölçeği, şekiller resmi VS-050 modellerinden alındı
- Flanş aşağı bakan başlangıç pozisyonunda 266 mm yükseklik (tüm eklemler 0° iken 370 mm)
- 6 hareketli eklem: J1 ±170°, J2 ±120°, J3 −120° ile +150° arası, J4 ±270°, J5 −110° ile +115° arası, J6 ±360° (kendi kendine çarpma yazılımla kontrol edildi)
- Her parça 256 × 256 mm tablaya sığar (Bambu Lab P1S için tasarlandı)
- Genişletilebilir flanş: Ø20 mm, 4 adet M3 delik (PCD 13 mm) ve konum pimi; kendi uç efektörünüz için 8 delikli (PCD 30 mm) ve 4 delikli (PCD 22 mm) isteğe bağlı Ø40 mm takım plakası

## Dosyalar

Tüm parçalar tek dosyada ya da her parça için bir STL: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| Dosya | Parça | Adet | Destek |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | Taban | 1 | Evet |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | J1 döner gövde | 1 | Evet |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | J1 kama | 1 | Hayır |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | J2 üst kol (yan yatırarak bas) | 1 | Evet |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | J3 dirsek | 1 | Evet |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | J4 ön kol | 1 | Evet |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | J4 kama | 1 | Hayır |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | J5 bilek | 1 | Evet |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | J6 flanş | 1 | Hayır |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | J6 kama | 1 | Hayır |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | Takım plakası (isteğe bağlı) | 1 | Hayır |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | Vida deliği kapağı 16 mm (isteğe bağlı) | 2 | Hayır |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | Vida deliği kapağı 14 mm (isteğe bağlı) | 2 | Hayır |

## Bağlantı elemanları

- M3 × 55 mm cıvata × 1 (J2), M3 × 45 mm × 1 (J3), M3 × 35 mm × 1 (J5)
- Naylon halkalı M3 emniyet somunu × 3
- İsteğe bağlı: takım plakasını sabitlemek için M3 sac vidası

J2, J3 ve J5 cıvatalarını kol elle hareket edecek ama pozisyonunu koruyacak kadar sıkın.

## Baskı ayarları

- PLA veya PETG, 0.2 mm katman, 3 duvar
- Taban ve beş kol uzvu için ağaç destek (otomatik), yalnızca parçanın altına
- Taban: %40–50 doluluk ya da masaya sabitleyin. Kol uzandığında taban devrilebilir
- Diğer parçalar: %15–20 doluluk
- 3MF dosyasını Bambu Studio’da açıp otomatik yerleştirmeyi kullanın. Yaklaşık 2 tabla gerekir

## Montaj

1. J1 döner gövdeyi tabanın miline takın ve J1 kamayı yandan sürün.
2. J2 üst kolu J1’in kulakları arasına yerleştirin, M3 × 55 cıvatayı geçirin ve emniyet somununu sıkın.
3. J3 dirseği M3 × 45 cıvatayla J2’nin ucuna takın.
4. J4 ön kolu J3’ün miline takın ve J4 kamayı sokun.
5. J5 bileği M3 × 35 cıvatayla J4’ün ucuna takın.
6. J6 flanşı J5’e takın ve J6 kamayı sokun. Uç efektör takacağınız zaman takım plakasını ekleyin.

## Geçme ipuçları

- Geçme boşlukları (taraf başına 0.2 mm) tipik bir P1S’e göre ayarlandı.
- Kama çok sıkıysa zımparalayın. Gevşekse bir kat bant sarın.
- Gerçek kolun bazı yüzeyleri dik olduğundan desteğe değen yüzeylerde iz kalır.

## Dosyaları yeniden oluşturma

Parçalar Python (manifold3d ve trimesh) ile üretilir. STL ve 3MF dosyalarını, kontrol raporunu ve önizleme görsellerini yeniden oluşturmak için:

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## Lisans

Uzuv şekilleri DENSO WAVE INCORPORATED’ın VS-050 modellerinden (MIT ve BSD 3-Clause) denso_robot_ros2 ve vs050_mujoco üzerinden türetildi. Bu depodaki diğer her şey MIT Lisansı altındadır. Bkz. [LICENSE](LICENSE).

Bu bir hayran yapımı modeldir. DENSO ile bağlantılı değildir ve DENSO tarafından onaylanmamıştır.
