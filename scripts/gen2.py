"""VS-050 desk model built from the real DENSO link meshes (repo assets/vs050, MIT), scale 1:2.5."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, manifold3d as mf
import gen as G, realmesh
M = mf.Manifold; CS = mf.CrossSection
cyl, cyl_y, box, hexprism_y, union, hull = G.cyl, G.cyl_y, G.box, G.hexprism_y, G.union, G.hull
ROLL = G.ROLL; shaft, socket_cut, key_part, head_len = G.shaft, G.socket_cut, G.key_part, G.head_len
NYLOCK_H = 4.0
FLOOR = 1.6

# measured clevis faces (y, mm) at each pitch joint: (outer-, inner-, inner+, outer+), tongue (lo, hi)
CLEVIS = {2: dict(o=(-39.5, 37.25), g=(-22.25, 22.25), t=(-21.75, 21.75), cb=16.0, bolt='M3×55'),
          3: dict(o=(-32.0, 31.75), g=(-17.75, 18.5), t=(-17.5, 18.0), cb=14.0, bolt='M3×45'),
          5: dict(o=(-18.0, 20.0), g=(-11.75, 16.0), t=(-11.5, 9.75), cb=6.6, bolt='M3×35')}

def bolt_cuts(j, x=0.0, z=0.0):
    c = CLEVIS[j]; (o0, o1), (g0, g1) = c['o'], c['g']
    cuts = [cyl_y(o0 - 5, o1 + 5, G.BOLT_HOLE_PRONG / 2, x, z)]
    if j in (2, 3):   # head on -y with flexible floor, nylock on +y
        cuts.append(cyl_y(o0 - 5, g0 - FLOOR, c['cb'] / 2, x, z))
        cuts.append(cyl_y(g1 + FLOOR + NYLOCK_H, o1 + 5, c['cb'] / 2, x, z))
        cuts.append(hexprism_y(g1 + FLOOR, g1 + FLOOR + NYLOCK_H + 0.01, G.NUT_RC, x, z))
    else:             # J5: thin prongs -> head on +y, nylock on -y
        cuts.append(cyl_y(g1 + 1.2, o1 + 5, c['cb'] / 2, x, z))
        cuts.append(hexprism_y(o0 - 5, g0 - FLOOR, G.NUT_RC, x, z))
    return union(*cuts)

def build():
    L = {n: realmesh.load(n) for n in realmesh.NAMES}
    P = {}
    # base: real shape + J1 shaft on top
    zb = G.OFF[1][2]
    P['base'] = L['base_link'] + shaft(ROLL[1]).translate([0, 0, zb])
    # J1: real shape, socket at bottom, thrust ring, J2 bolt
    j1 = L['J1'] + (cyl(0, 0.5, 16.5) - cyl(-1, 1, 11.6))
    j1 = j1 - socket_cut(ROLL[1], x_out=36)
    j1 = j1 - bolt_cuts(2, 0, G.OFF[2][2])
    P['j1'] = j1
    # J2 upper arm: tongue (J2) + clevis (J3)
    j2 = L['J2'] - cyl_y(-30, 30, 1.7, 0, 0)          # Ø3.4 free hole in tongue
    j2 = j2 - bolt_cuts(3, 0, G.OFF[3][2])
    P['j2'] = j2
    # J3: tongue at J3, shaft up for J4
    x4, z4 = G.OFF[4][0], G.OFF[4][2]
    j3 = L['J3'] - cyl_y(-30, 30, 1.7, 0, 0)
    j3 = j3 + shaft(ROLL[4]).translate([x4, 0, z4])
    P['j3'] = j3
    # J4: remove hidden stub below z=0, socket at bottom, J5 clevis bolt
    j4 = L['J4'] ^ box(-60, 60, -60, 60, 0, 200)
    j4 = j4 + (cyl(0, 0.45, 12) - cyl(-1, 1, 8.6))   # thrust ring on J3 top face
    j4 = j4 - socket_cut(ROLL[4], x_out=22)
    j4 = j4 - bolt_cuts(5, 0, G.OFF[5][2])
    P['j4'] = j4
    # J5: tongue (+ spacer boss to fill +y gap), socket on top for flange shaft
    j5 = L['J5'] + cyl_y(CLEVIS[5]['t'][1] - 0.5, 10.35, 6.0)   # J4 inner face at y=10.6 next to its Ø16 pocket
    j5 = j5 - cyl_y(-30, 30, 1.7, 0, 0)
    ztop = G.OFF[6][2] - 3.0     # J5 top face (z=25)
    j5 = j5 - socket_cut(ROLL[6], x_out=14).mirror([0, 0, 1]).translate([0, 0, ztop])
    P['j5'] = j5
    # J6 flange (replaces the tiny visual flange): Ø20, face 2 mm beyond the real flange plane
    f = hull(cyl(-3, -2.4, 9.4), cyl(-2.4, 1.4, 10), cyl(1.4, 2, 9.4))
    f = f + shaft(ROLL[6]).mirror([0, 0, 1]).translate([0, 0, -3])
    cuts = [cyl(1.2, 3, 2.5)]                                   # Ø5 pilot recess 0.8 deep
    for a in np.radians([45, 135, 225, 315]):
        cuts.append(cyl(-2.5, 3, 1.3, x=6.5 * np.cos(a), y=6.5 * np.sin(a)))   # M3 self-tap
    cuts.append(cyl(-1, 3, 1.05, x=6.5, y=0))                   # Ø2.1 pin hole
    cuts.append(box(9.2, 11, -0.5, 0.5, -4, 3))                 # zero mark
    P['j6_flange'] = f - union(*cuts)
    # adapter plate Ø40 (face of flange at z=2 in J6 frame)
    a = hull(cyl(0, 0.8, 19.2), cyl(0.8, 3.2, 20), cyl(3.2, 4, 19.2))
    a = a + cyl(-0.7, 0.01, 2.35) + cyl(-2.5, 0.01, 0.95, x=6.5, y=0)
    ac = [cyl(-2, 6, 1.0)]
    for ang in np.radians([45, 135, 225, 315]):
        x, y = 6.5 * np.cos(ang), 6.5 * np.sin(ang)
        ac += [cyl(-2, 6, 1.7, x=x, y=y), cyl(1.4, 6, 3.1, x=x, y=y)]
    for ang in np.radians(np.arange(0, 360, 45) + 22.5):
        ac.append(cyl(-2, 6, 1.3, x=15 * np.cos(ang), y=15 * np.sin(ang)))      # 8× M3 PCD30
    for ang in np.radians([0, 90, 180, 270]):
        ac.append(cyl(-2, 6, 1.3, x=11 * np.cos(ang), y=11 * np.sin(ang)))      # 4× M3 PCD22
    P['adapter'] = (a - union(*ac)).translate([0, 0, 2])
    P['key_j1'] = key_part(ROLL[1], 36, grip=3.0)
    P['key_j4'] = key_part(ROLL[4], 22, grip=2.0)
    P['key_j6'] = key_part(ROLL[6], 14, grip=1.5).mirror([0, 0, 1]).translate([0, 0, ztop])
    # optional cosmetic caps for the big bolt pockets
    P['cap16'] = hull(cyl(0, 2.5, 7.92), cyl(2.5, 3, 7.5))
    P['cap14'] = hull(cyl(0, 2.5, 6.92), cyl(2.5, 3, 6.5))
    return P
FRAME = {'base': 0, 'j1': 1, 'key_j1': 1, 'j2': 2, 'j3': 3, 'j4': 4, 'key_j4': 4, 'j5': 5, 'key_j6': 5,
         'j6_flange': 6, 'adapter': 6}
def place(P, q, skip=('cap16', 'cap14')):
    Ts = G.fk(q)
    return {n: m.transform(Ts[FRAME[n]][:3, :].tolist()) for n, m in P.items() if n not in skip}
