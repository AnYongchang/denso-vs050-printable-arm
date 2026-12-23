[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# Braço robótico de mesa DENSO VS-050 para imprimir

<img src="preview/printed_1to4.jpg" alt="Impresso e montado: a versão 1:4" width="380">

Impresso e montado: a versão 1:4 · [arquivos da versão 1:4](mini_1to4/)

Um modelo em escala 1:2.5 do braço robótico de seis eixos DENSO VS-050, com juntas móveis, feito para impressão 3D. O formato dos elos vem dos modelos 3D oficiais do VS-050, então ele parece o robô de verdade.

![VS-050 real (à esquerda) e o modelo para imprimir (à direita)](preview/compare_home_flange_down.png)

[Mais imagens de prévia](preview/)

**Versão pequena:** um modelo 1:4 com superfícies lisas está em [`mini_1to4/`](mini_1to4/). Ele tem 167 mm de altura com o flange para baixo, usa cerca de um quarto do plástico, cabe em uma única placa de impressão e vem com um guia de montagem ilustrado.

## Especificações

- Escala 1:2.5 do DENSO VS-050, com formas tiradas dos modelos oficiais do VS-050
- 266 mm de altura na posição inicial com o flange para baixo (370 mm com todas as juntas em 0°)
- 6 juntas móveis: J1 ±170°, J2 ±120°, J3 de −120° a +150°, J4 ±270°, J5 de −110° a +115°, J6 ±360° (autocolisão verificada em software)
- Todas as peças cabem numa mesa de 256 × 256 mm (feito para a Bambu Lab P1S)
- Flange expansível: Ø20 mm com 4 furos M3 (PCD 13 mm) e um pino de posicionamento; placa de ferramenta opcional de Ø40 mm com 8 furos (PCD 30 mm) e 4 furos (PCD 22 mm) para o seu próprio efetuador

## Arquivos

Todas as peças num só arquivo, ou um STL por peça: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| Arquivo | Peça | Qtd. | Suportes |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | Base | 1 | Sim |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | Torre J1 | 1 | Sim |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | Chaveta J1 | 1 | Não |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | Braço superior J2 (imprimir deitado de lado) | 1 | Sim |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | Cotovelo J3 | 1 | Sim |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | Antebraço J4 | 1 | Sim |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | Chaveta J4 | 1 | Não |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | Punho J5 | 1 | Sim |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | Flange J6 | 1 | Não |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | Chaveta J6 | 1 | Não |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | Placa de ferramenta (opcional) | 1 | Não |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | Tampa de furo 16 mm (opcional) | 2 | Não |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | Tampa de furo 14 mm (opcional) | 2 | Não |

## Parafusos e porcas

- Parafuso M3 × 55 mm × 1 (J2), M3 × 45 mm × 1 (J3), M3 × 35 mm × 1 (J5)
- Porca autotravante M3 com náilon × 3
- Opcional: parafusos autoatarraxantes M3 para fixar a placa de ferramenta

Aperte os parafusos de J2, J3 e J5 até o braço se mover com a mão mas manter a posição.

## Configurações de impressão

- PLA ou PETG, camadas de 0.2 mm, 3 paredes
- Suportes em árvore (automáticos) para a base e os cinco elos do braço, só embaixo da peça
- Base: preenchimento de 40–50 %, ou prenda na mesa. A base pode tombar com o braço esticado
- Demais peças: preenchimento de 15–20 %
- Abra o 3MF no Bambu Studio e use Organizar automaticamente. São cerca de 2 placas

## Montagem

1. Coloque a torre J1 no eixo da base e deslize a chaveta J1 pela lateral.
2. Coloque o braço superior J2 entre as orelhas de J1, passe o parafuso M3 × 55 e aperte uma porca autotravante.
3. Encaixe o cotovelo J3 na ponta de J2 com o parafuso M3 × 45.
4. Coloque o antebraço J4 no eixo de J3 e insira a chaveta J4.
5. Encaixe o punho J5 na ponta de J4 com o parafuso M3 × 35.
6. Coloque o flange J6 em J5 e insira a chaveta J6. Adicione a placa de ferramenta quando for montar um efetuador.

## Dicas de encaixe

- As folgas de encaixe (0.2 mm por lado) foram pensadas para uma P1S comum.
- Se uma chaveta estiver muito justa, lixe. Se estiver folgada, passe uma camada de fita.
- Algumas superfícies do robô real são bem inclinadas, então as faces impressas sobre suportes vão ficar marcadas.

## Gerar os arquivos de novo

As peças são geradas em Python (manifold3d e trimesh). Para gerar de novo os STL e o 3MF, o relatório de verificação e as imagens de prévia:

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## Licença

O formato dos elos é derivado dos modelos do VS-050 da DENSO WAVE INCORPORATED (MIT e BSD 3-Clause), via denso_robot_ros2 e vs050_mujoco. Todo o resto deste repositório está sob a licença MIT. Veja [LICENSE](LICENSE).

Este é um modelo feito por fã. Não tem vínculo com a DENSO nem aprovação dela.
