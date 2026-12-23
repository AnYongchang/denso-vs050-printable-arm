[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt-BR.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Türkçe](README.tr.md) | [Tiếng Việt](README.vi.md) | [ไทย](README.th.md) | [Bahasa Indonesia](README.id.md) | [العربية](README.ar.md)

# Bras robotique de bureau DENSO VS-050 à imprimer

<img src="preview/printed_1to4.jpg" alt="Imprimé et assemblé : la version 1:4" width="380">

Imprimé et assemblé : la version 1:4 · [fichiers de la version 1:4](mini_1to4/)

Une maquette au 1:2.5 du bras robotique six axes DENSO VS-050, avec des articulations mobiles, conçue pour l’impression 3D. La forme des segments vient des modèles 3D officiels du VS-050 : elle ressemble au vrai robot.

![VS-050 réel (à gauche) et la maquette imprimable (à droite)](preview/compare_home_flange_down.png)

[Plus d’images d’aperçu](preview/)

**Version réduite :** un modèle 1:4 aux surfaces lisses se trouve dans [`mini_1to4/`](mini_1to4/). Il mesure 167 mm bride vers le bas, utilise environ un quart du plastique, tient sur un seul plateau et s’accompagne d’un guide de montage illustré.

## Caractéristiques

- Échelle 1:2.5 du DENSO VS-050, formes tirées des modèles officiels du VS-050
- 266 mm de haut en position initiale, bride vers le bas (370 mm avec toutes les articulations à 0°)
- 6 articulations mobiles : J1 ±170°, J2 ±120°, J3 de −120° à +150°, J4 ±270°, J5 de −110° à +115°, J6 ±360° (auto-collisions vérifiées par logiciel)
- Chaque pièce tient sur un plateau de 256 × 256 mm (conçu pour la Bambu Lab P1S)
- Bride extensible : Ø20 mm avec 4 trous M3 (PCD 13 mm) et un pion de centrage ; plaque outil Ø40 mm en option avec 8 trous (PCD 30 mm) et 4 trous (PCD 22 mm) pour votre propre effecteur

## Fichiers

Toutes les pièces dans un seul fichier, ou un STL par pièce: [`VS050_printable_arm_all_parts.3mf`](VS050_printable_arm_all_parts.3mf), [`stl/`](stl/)

| Fichier | Pièce | Qté | Supports |
|---|---|---|---|
| [`01_base.stl`](stl/01_base.stl) | Socle | 1 | Oui |
| [`02_J1_turret.stl`](stl/02_J1_turret.stl) | Tourelle J1 | 1 | Oui |
| [`03_J1_key.stl`](stl/03_J1_key.stl) | Clavette J1 | 1 | Non |
| [`04_J2_upper_arm.stl`](stl/04_J2_upper_arm.stl) | Bras J2 (à imprimer couché sur le côté) | 1 | Oui |
| [`05_J3_elbow.stl`](stl/05_J3_elbow.stl) | Coude J3 | 1 | Oui |
| [`06_J4_forearm.stl`](stl/06_J4_forearm.stl) | Avant-bras J4 | 1 | Oui |
| [`07_J4_key.stl`](stl/07_J4_key.stl) | Clavette J4 | 1 | Non |
| [`08_J5_wrist.stl`](stl/08_J5_wrist.stl) | Poignet J5 | 1 | Oui |
| [`09_J6_flange.stl`](stl/09_J6_flange.stl) | Bride J6 | 1 | Non |
| [`10_J6_key.stl`](stl/10_J6_key.stl) | Clavette J6 | 1 | Non |
| [`11_tool_plate_optional.stl`](stl/11_tool_plate_optional.stl) | Plaque outil (option) | 1 | Non |
| [`12_hole_cap_16mm_optional_x2.stl`](stl/12_hole_cap_16mm_optional_x2.stl) | Cache de vis 16 mm (option) | 2 | Non |
| [`13_hole_cap_14mm_optional_x2.stl`](stl/13_hole_cap_14mm_optional_x2.stl) | Cache de vis 14 mm (option) | 2 | Non |

## Visserie

- Vis M3 × 55 mm × 1 (J2), M3 × 45 mm × 1 (J3), M3 × 35 mm × 1 (J5)
- Écrou nylstop M3 × 3
- En option : vis autotaraudeuses M3 pour fixer la plaque outil

Serrez les vis de J2, J3 et J5 jusqu’à ce que le bras bouge à la main mais garde sa position.

## Réglages d’impression

- PLA ou PETG, couches de 0.2 mm, 3 parois
- Supports arborescents (auto) pour le socle et les cinq segments du bras, seulement sous la pièce
- Socle : remplissage 40–50 %, ou fixez-le au bureau. Le socle peut basculer quand le bras est tendu
- Autres pièces : remplissage 15–20 %
- Ouvrez le 3MF dans Bambu Studio et utilisez l’agencement automatique. Il faut environ 2 plateaux

## Montage

1. Posez la tourelle J1 sur l’axe du socle et glissez la clavette J1 par le côté.
2. Placez le bras J2 entre les chapes de J1, passez la vis M3 × 55 et serrez un écrou nylstop.
3. Montez le coude J3 au bout de J2 avec la vis M3 × 45.
4. Posez l’avant-bras J4 sur l’axe de J3 et insérez la clavette J4.
5. Montez le poignet J5 au bout de J4 avec la vis M3 × 35.
6. Insérez la bride J6 dans J5, puis la clavette J6. Ajoutez la plaque outil quand vous montez un effecteur.

## Conseils d’ajustement

- Les jeux d’ajustement (0.2 mm par côté) sont prévus pour une P1S classique.
- Si une clavette est trop serrée, poncez-la. Si elle est trop lâche, ajoutez une couche de ruban adhésif.
- Certaines surfaces du vrai robot sont très inclinées : les faces imprimées sur supports garderont des traces.

## Régénérer les fichiers

Les pièces sont générées en Python (manifold3d et trimesh). Pour régénérer les STL et le 3MF, le rapport de vérification et les images d’aperçu :

```bash
pip install -r requirements.txt
python scripts/export.py
python scripts/render.py
```

## Licence

La forme des segments est dérivée des modèles VS-050 de DENSO WAVE INCORPORATED (MIT et BSD 3-Clause), via denso_robot_ros2 et vs050_mujoco. Tout le reste de ce dépôt est sous licence MIT. Voir [LICENSE](LICENSE).

Il s’agit d’une maquette réalisée par un amateur. Elle n’est ni affiliée à DENSO ni approuvée par DENSO.
