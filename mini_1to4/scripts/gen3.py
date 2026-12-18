"""VS-050 desk model, small 1:4 version with smoothed real DENSO link shapes. All units mm."""
import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'scripts'))
import numpy as np, manifold3d as mf
import gen as G, smooth
M = mf.Manifold; CS = mf.CrossSection
cyl, cyl_y, box, hexprism_y, union, hull = G.cyl, G.cyl_y, G.box, G.hexprism_y, G.union, G.hull
K = 2.5 / 4.0                     # from the 1:2.5 model to 1:4
MESH_SCALE = 1000.0 / 4.0
SIGMA = {'base_link': 1.2, 'J1': 0.7, 'J2': 0.7, 'J3': 0.8, 'J4': 0.5, 'J5': 0.35, 'J6': 0.3}
OFF = {i: tuple(v * K for v in G.OFF[i]) for i in G.OFF}
AXIS = G.AXIS
ROLL = {1: dict(d=14, dg=10, tp=3.5, hk=2.2, arm=3.5),
        4: dict(d=10, dg=7, tp=3.0, hk=2.0, arm=3.0),
        6: dict(d=6, dg=4, tp=2.4, hk=1.8, arm=2.2)}
shaft, socket_cut, key_part = G.shaft, G.socket_cut, G.key_part
# measured clevis faces of the 1:2.5 model, scaled
C25 = {2: dict(o=(-39.5, 37.25), g=(-22.25, 22.25), t=(-21.75, 21.75), cb=16.0),
       3: dict(o=(-32.0, 31.75), g=(-17.75, 18.5), t=(-17.5, 18.0), cb=14.0),
       5: dict(o=(-18.0, 20.0), g=(-11.75, 16.0), t=(-11.5, 9.75), cb=6.6)}
CLEVIS = {j: {k: (tuple(x * K for x in v) if isinstance(v, tuple) else v * K) for k, v in c.items()} for j, c in C25.items()}
# hardware
M3 = dict(hole=3.3, free=3.4, nut_rc=3.3, nut_h=4.0, head_d=5.5, head_h=3.0)
M2 = dict(hole=2.3, free=2.5, nut_rc=2.5, nut_h=3.0, head_d=3.8, head_h=2.0)
FLOOR = 1.6
# J2/J3: socket head on -y (inside counterbore), nylock on +y. seat = y of the head's bearing face.
BOLT = {2: dict(size='M3', L=40, seat=-17.5), 3: dict(size='M3', L=35, seat=-16.0)}
# J5: M2 head hidden inside the J5 tongue, nylock on the -y side of J4
J5_BOSS_Y1 = 10.35 * K            # J5 spacer boss end (J4 inner face is at 10.6*K)
J5_HEAD_POCKET = 2.3
BOLT[5] = dict(size='M2', L=16, seat=J5_BOSS_Y1 - J5_HEAD_POCKET)

def pitch_cuts(j, x=0.0, z=0.0):
    c = CLEVIS[j]; (o0, o1), (g0, g1) = c['o'], c['g']; b = BOLT[j]
    if j in (2, 3):
        h = M3
        return union(cyl_y(o0 - 5, o1 + 5, h['hole'] / 2, x, z),
                     cyl_y(o0 - 5, b['seat'], c['cb'] / 2, x, z),                 # head counterbore (cosmetic size)
                     cyl_y(g1 + FLOOR + h['nut_h'], o1 + 5, c['cb'] / 2, x, z),
                     hexprism_y(g1 + FLOOR, g1 + FLOOR + h['nut_h'] + 0.01, h['nut_rc'], x, z))
    h = M2   # J5 clevis on J4: big hole on +y prong for the head, nylock pocket on -y
    return union(cyl_y(o0 - 5, o1 + 5, h['hole'] / 2, x, z),
                 cyl_y(g1 - 6, o1 + 5, h['head_d'] / 2 + 0.4, x, z),
                 hexprism_y(o0 - 5, g0 - 1.0, h['nut_rc'], x, z))

def bolt_report():
    out = {}
    for j in (2, 3, 5):
        c = CLEVIS[j]; b = BOLT[j]; h = M3 if b['size'] == 'M3' else M2
        if j in (2, 3):
            nut0, nut1 = c['g'][1] + FLOOR, c['g'][1] + FLOOR + h['nut_h']
            tip = b['seat'] + b['L']; head_out = b['seat'] - h['head_h']
            out[j] = dict(bolt=f"{b['size']}x{b['L']}", head_top=round(head_out, 2), outer_minus=round(c['o'][0], 2),
                          nut=(round(nut0, 2), round(nut1, 2)), tip=round(tip, 2), outer_plus=round(c['o'][1], 2),
                          floor=round(c['g'][0] - b['seat'], 2))
        else:
            nut1, nut0 = c['g'][0] - 1.0, c['g'][0] - 1.0 - h['nut_h']
            tip = b['seat'] - b['L']
            out[j] = dict(bolt=f"{b['size']}x{b['L']}", seat=round(b['seat'], 2), nut=(round(nut0, 2), round(nut1, 2)),
                          tip=round(tip, 2), outer_minus=round(c['o'][0], 2))
    return out

def flange_and_adapter():
    # J6 flange Ø13, M2 pattern on PCD 8
    f = hull(cyl(-2.0, -1.5, 6.0), cyl(-1.5, 0.9, 6.5), cyl(0.9, 1.3, 6.1))
    f = f + shaft(ROLL[6]).mirror([0, 0, 1]).translate([0, 0, -2.0])
    cuts = [cyl(0.7, 3, 1.6)]                                    # Ø3.2 pilot recess 0.6 deep
    for a in np.radians([45, 135, 225, 315]):
        cuts.append(cyl(-1.6, 3, 0.8, x=4.0 * np.cos(a), y=4.0 * np.sin(a)))   # M2 self-tap Ø1.6
    cuts.append(cyl(-0.6, 3, 0.75, x=4.0, y=0))                  # Ø1.5 pin hole
    cuts.append(box(5.9, 7, -0.35, 0.35, -3, 2))                 # zero mark
    flange = f - union(*cuts)
    # adapter plate Ø26 (sits on flange face at z=1.3)
    a = hull(cyl(0, 0.6, 12.4), cyl(0.6, 2.4, 13), cyl(2.4, 3.0, 12.4))
    a = a + cyl(-0.5, 0.01, 1.45) + cyl(-1.6, 0.01, 0.65, x=4.0, y=0)
    ac = []
    for ang in np.radians([45, 135, 225, 315]):
        x, y = 4.0 * np.cos(ang), 4.0 * np.sin(ang)
        ac += [cyl(-2, 6, 1.2, x=x, y=y), cyl(1.0, 6, 2.15, x=x, y=y)]  # M2 through + head counterbore
    for ang in np.radians(np.arange(0, 360, 45) + 22.5):
        ac.append(cyl(-2, 6, 0.8, x=10 * np.cos(ang), y=10 * np.sin(ang)))   # 8x M2 self-tap PCD20
    for ang in np.radians([0, 90, 180, 270]):
        ac.append(cyl(-2, 6, 0.8, x=7.2 * np.cos(ang), y=7.2 * np.sin(ang)))  # 4x M2 self-tap PCD14.4
    adapter = (a - union(*ac)).translate([0, 0, 1.3])
    return flange, adapter

def load_links():
    return {n: smooth.load(n, MESH_SCALE, sigma=SIGMA[n], target_faces=120000) for n in smooth.realmesh.NAMES}

def build(L=None):
    L = L or load_links(); P = {}
    zb = OFF[1][2]
    P['base'] = (L['base_link'] ^ box(-80, 80, -80, 80, -1, zb)) + (shaft(ROLL[1]) + cyl(-1.0, 0.5, ROLL[1]['d'] / 2)).translate([0, 0, zb])
    j1 = L['J1'] + (cyl(0, 0.5, 10.3) - cyl(-1, 1, 7.35))
    j1 = j1 - socket_cut(ROLL[1], x_out=22.5)
    j1 = j1 - pitch_cuts(2, 0, OFF[2][2])
    P['j1'] = j1
    j2 = L['J2'] - cyl_y(-30, 30, M3['free'] / 2, 0, 0)
    j2 = j2 - pitch_cuts(3, 0, OFF[3][2])
    P['j2'] = j2
    x4, z4 = OFF[4][0], OFF[4][2]
    j3 = L['J3'] - cyl_y(-30, 30, M3['free'] / 2, 0, 0)
    j3 = j3 + (shaft(ROLL[4]) + cyl(-1.0, 0.5, ROLL[4]['d'] / 2)).translate([x4, 0, z4])
    P['j3'] = j3
    j4 = L['J4'] ^ box(-40, 40, -40, 40, 0, 150)
    j4 = j4 + (cyl(0, 0.45, 7.5) - cyl(-1, 1, 5.4))
    j4 = j4 - socket_cut(ROLL[4], x_out=14)
    j4 = j4 - pitch_cuts(5, 0, OFF[5][2])
    P['j4'] = j4
    t1 = CLEVIS[5]['t'][1]
    j5 = L['J5'] + cyl_y(t1 - 0.3, J5_BOSS_Y1, 3.75)
    j5 = j5 - cyl_y(-30, 30, M2['free'] / 2, 0, 0)
    j5 = j5 - cyl_y(BOLT[5]['seat'], 20, M2['head_d'] / 2 + 0.4)     # head pocket inside the tongue
    ztop = OFF[6][2] - 1.875        # J5 top face (real mesh) = flange back face
    j5 = j5 - socket_cut(ROLL[6], x_out=9).mirror([0, 0, 1]).translate([0, 0, ztop])
    P['j5'] = j5
    fl, ad = flange_and_adapter()
    P['j6_flange'] = fl.translate([0, 0, 0.125])
    P['adapter'] = ad.translate([0, 0, 0.125])
    P['key_j1'] = key_part(ROLL[1], 22.5, grip=2.0)
    P['key_j4'] = key_part(ROLL[4], 14, grip=1.5)
    P['key_j6'] = key_part(ROLL[6], 9, grip=1.2).mirror([0, 0, 1]).translate([0, 0, ztop])
    P['cap10'] = hull(cyl(0, 1.6, 4.92), cyl(1.6, 2.0, 4.6))     # optional caps for the J2 / J3 bolt pockets
    P['cap875'] = hull(cyl(0, 1.6, 4.3), cyl(1.6, 2.0, 4.0))
    return P
FRAME = {'base': 0, 'j1': 1, 'key_j1': 1, 'j2': 2, 'j3': 3, 'j4': 4, 'key_j4': 4, 'j5': 5, 'key_j6': 5,
         'j6_flange': 6, 'adapter': 6}
def fk(q):
    T = [np.eye(4)]
    for i in range(1, 7):
        A = np.eye(4); A[:3, 3] = OFF[i]; A[:3, :3] = G.rot(AXIS[i], q[i - 1]); T.append(T[-1] @ A)
    return T
def place(P, q, skip=('cap10', 'cap875')):
    Ts = fk(q)
    return {n: m.transform(Ts[FRAME[n]][:3, :].tolist()) for n, m in P.items() if n not in skip}
