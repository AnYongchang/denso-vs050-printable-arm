[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# Brazo robótico de escritorio DENSO VS-050 para imprimir

<img src="preview/printed_1to4.jpg" alt="Impreso y montado: la versión 1:4" width="380">

Impreso y montado: la versión 1:4 · [archivos de la versión 1:4](mini_1to4/)

Modelo a escala 1:2.5 del brazo robótico de seis ejes DENSO VS-050, con articulaciones móviles y pensado para impresión 3D. La forma de los eslabones sale de los modelos 3D oficiales del VS-050, así que se ve como el robot real.

![VS-050 real (izquierda) y el modelo imprimible (derecha)](preview/compare_home_flange_down.png)

[Más imágenes de vista previa](preview/)

**Versión pequeña:** en [`mini_1to4/`](mini_1to4/) hay un modelo 1:4 con superficies suaves. Mide 167 mm de alto con la brida hacia abajo, usa una cuarta parte del plástico, cabe en una sola placa de impresión e incluye una guía de montaje ilustrada.

## Características

- Escala 1:2.5 del DENSO VS-050, con formas tomadas de los modelos oficiales del VS-050
- 266 mm de alto en la posición inicial con la brida hacia abajo (370 mm con todas las articulaciones a 0°)
- 6 articulaciones móviles: J1 ±170°, J2 ±120°, J3 de −120° a +150°, J4 ±270°, J5 de −110° a +115°, J6 ±360° (colisiones propias comprobadas por software)
- Todas las piezas caben en una cama de 256 × 256 mm (diseñado para la Bambu Lab P1S)
- Brida ampliable: Ø20 mm con 4 agujeros M3 (PCD 13 mm) y un pasador de centrado; placa de herramienta opcional de Ø40 mm con 8 agujeros (PCD 30 mm) y 4 agujeros (PCD 22 mm) para tu propio efector final

## Archivos

Todas las piezas en un solo archivo, o un STL por pieza: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| Archivo | Pieza | Cant. | Soportes |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | Base | 1 | Sí |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | Torreta J1 | 1 | Sí |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | Chaveta J1 | 1 | No |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | Brazo superior J2 (imprimir tumbado de lado) | 1 | Sí |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | Codo J3 | 1 | Sí |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | Antebrazo J4 | 1 | Sí |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | Chaveta J4 | 1 | No |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | Muñeca J5 | 1 | Sí |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | Brida J6 | 1 | No |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | Chaveta J6 | 1 | No |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | Placa de herramienta (opcional) | 1 | No |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | Tapa de agujero 16 mm (opcional) | 2 | No |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | Tapa de agujero 14 mm (opcional) | 2 | No |

## Tornillería

- Tornillo M3 × 55 mm × 1 (J2), M3 × 45 mm × 1 (J3), M3 × 35 mm × 1 (J5)
- Tuerca autoblocante M3 con nailon × 3
- Opcional: tornillos autorroscantes M3 para fijar la placa de herramienta

Aprieta los tornillos de J2, J3 y J5 hasta que el brazo se mueva con la mano pero mantenga la posición.

## Ajustes de impresión

- PLA o PETG, capas de 0.2 mm, 3 perímetros
- Soportes de árbol (automáticos) para la base y los cinco eslabones, solo debajo de la pieza
- Base: relleno del 40–50 %, o fíjala a la mesa. La base puede volcar con el brazo estirado
- Resto de piezas: relleno del 15–20 %
- Abre el 3MF en Bambu Studio y usa Ordenar automáticamente. Hacen falta unas 2 placas

## Montaje

1. Coloca la torreta J1 en el eje de la base y mete la chaveta J1 por el lateral.
2. Coloca el brazo superior J2 entre las orejetas de J1, pasa el tornillo M3 × 55 y aprieta una tuerca autoblocante.
3. Monta el codo J3 en el extremo de J2 con el tornillo M3 × 45.
4. Coloca el antebrazo J4 en el eje de J3 y mete la chaveta J4.
5. Monta la muñeca J5 en el extremo de J4 con el tornillo M3 × 35.
6. Mete la brida J6 en J5 y coloca la chaveta J6. Añade la placa de herramienta cuando montes un efector final.

## Consejos de ajuste

- Las holguras de ajuste (0.2 mm por lado) están pensadas para una P1S normal.
- Si una chaveta entra muy justa, líjala. Si queda floja, añade una capa de cinta.
- Algunas superficies del robot real son muy inclinadas, así que las caras impresas sobre soportes tendrán marcas.

## Volver a generar los archivos

Las piezas se generan con Python (manifold3d y trimesh). Para volver a generar los STL y el 3MF, el informe de comprobación y las imágenes de vista previa:

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## Licencia

La forma de los eslabones deriva de los modelos del VS-050 de DENSO WAVE INCORPORATED (MIT y BSD 3-Clause), a través de denso_robot_ros2 y vs050_mujoco. Todo lo demás de este repositorio está bajo licencia MIT. Consulta [LICENSE](LICENSE).

Es un modelo hecho por un aficionado. No está afiliado a DENSO ni cuenta con su aprobación.
