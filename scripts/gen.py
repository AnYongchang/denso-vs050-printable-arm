"""Printable posable DENSO VS-050 desk model, scale 1:2.5. All units mm."""
import numpy as np, manifold3d as mf
M = mf.Manifold; CS = mf.CrossSection
SEG = 96
S = 2.5  # scale divisor

# ---------- primitives ----------
def cyl(z0, z1, r0, r1=None, x=0.0, y=0.0, seg=SEG):
    r1 = r0 if r1 is None else r1
    return M.cylinder(z1 - z0, r0, r1, seg).translate([x, y, z0])
def cyl_y(y0, y1, r, x=0.0, z=0.0, seg=SEG):      # cylinder along y
    c = M.cylinder(y1 - y0, r, r, seg).rotate([-90, 0, 0])   # z -> y
    return c.translate([x, y0, z])
def box(x0, x1, y0, y1, z0, z1):
    return M.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def hull(*ms): return M.batch_hull(list(ms))
def union(*ms): return M.batch_boolean(list(ms), mf.OpType.Add)
def hexprism_y(y0, y1, rc, x=0.0, z=0.0):            # hex nut pocket along y
    cs = CS.circle(rc, 6)
    return cs.extrude(y1 - y0).rotate([-90, 0, 0]).translate([x, y0, z])

# ---------- kinematics (VS-050, from assets/vs050/vs050.xml, /2.5) ----------
OFF = {1: (0, 0, 181.5 / S), 2: (0, 0, 163.5 / S), 3: (0, 0, 250 / S),
       4: (-10 / S, 0, 119.5 / S), 5: (0, 0, 135.5 / S), 6: (0, 0, 70 / S)}
AXIS = {1: 'z', 2: 'y', 3: 'y', 4: 'z', 5: 'y', 6: 'z'}
REAL_LIM = {1: (-170, 170), 2: (-120, 120), 3: (-125, 155), 4: (-270, 270), 5: (-120, 120), 6: (-360, 360)}

# ---------- joint hardware parameters ----------
CL = 0.2          # radial / per-side clearance
BOLT_HOLE_PRONG, BOLT_HOLE_TONGUE = 3.3, 3.5   # M3
CB_D = 6.2        # counterbore for M3 socket head
NUT_RC = 3.3      # hex pocket circumradius (M3 nut 5.5 AF + clearance)
T = 16.0          # tongue / slab thickness for all pitch joints
GAP = T + 2 * CL  # clevis gap 16.4

ROLL = {  # d shaft, dg groove, tp plate, hk key slot, arm (key leg)
    1: dict(d=22, dg=16, tp=5, hk=3.0, arm=5),
    4: dict(d=16, dg=11, tp=4, hk=2.5, arm=4),
    6: dict(d=9, dg=6, tp=3, hk=2.0, arm=3),
}
def head_len(p): return (p['d'] - p['dg']) / 2 + 1.5
def shaft(p):
    """Roll shaft standing on z=0 going +z (parent side)."""
    d, dg, tp, hk = p['d'], p['dg'], p['tp'], p['hk']
    c = (d - dg) / 2
    z = 0
    parts = [cyl(0, tp, d / 2), cyl(tp - 0.01, tp + hk, dg / 2),
             cyl(tp + hk, tp + hk + c, dg / 2, d / 2),
             cyl(tp + hk + c, tp + hk + c + 1.0, d / 2),
             cyl(tp + hk + c + 1.0, tp + hk + c + 1.5, d / 2, d / 2 - 0.5)]
    return union(*parts)
def key_width(p): return p['dg'] + 2 * p['arm']
def socket_cut(p, x_out):
    """Material to remove from the child: bore through plate z in[0,tp], slot, cavity. Slot opens toward -x."""
    d, dg, tp, hk = p['d'], p['dg'], p['tp'], p['hk']
    ws = key_width(p) + 0.4
    bore = cyl(-1, tp + 0.01, d / 2 + CL)
    chamfer = cyl(-1, 0.6, d / 2 + CL + 1.6, d / 2 + CL)
    slot_cs = CS.circle(ws / 2, SEG) + CS.square([x_out + 5, ws]).translate([-(x_out + 5), -ws / 2])
    slot = slot_cs.extrude(hk).translate([0, 0, tp])
    cav = cyl(tp, tp + hk + head_len(p) + 0.6, d / 2 + 0.3)
    return union(bore, chamfer, slot, cav)
def key_part(p, x_out, grip=4.0):
    """Horseshoe key, legs toward +x, grip tab sticking out at -x. Placed in child frame."""
    dg, tp, hk = p['dg'], p['tp'], p['hk']
    wk = key_width(p)
    outline = CS.circle(wk / 2, SEG) + CS.square([x_out + grip, wk]).translate([-(x_out + grip), -wk / 2])
    ru = dg / 2 + 0.1
    u = CS.circle(ru, SEG) + CS.square([wk, 2 * ru]).translate([0, -ru])
    k = (outline - u).extrude(hk - 0.3).translate([0, 0, tp + 0.15])
    grip = (CS.square([4, wk]).translate([-(x_out + 4), -wk / 2])).extrude(hk - 0.3).translate([0, 0, tp + 0.15])
    return k

def clevis_bolt_cuts(z, x=0.0, outer=GAP / 2 + 6, cb_depth=4.0, nut_depth=3.0):
    """Bolt hole along y at (x,z); counterbore on -y, hex pocket on +y."""
    return union(cyl_y(-outer - 1, outer + 1, BOLT_HOLE_PRONG / 2, x, z),
                 cyl_y(-outer - 1, -outer + cb_depth, CB_D / 2, x, z),
                 hexprism_y(outer - nut_depth, outer + 1, NUT_RC, x, z))
def prong_plate(prof_cs, p):
    """Two prong plates from an xz cross-section (CrossSection in x,y==z)."""
    y_in = GAP / 2
    a = prof_cs.extrude(p).rotate([90, 0, 0])       # xz-profile, extruded toward -y
    return a.translate([0, -y_in, 0]), a.translate([0, y_in + p, 0])
def chamfer_slab(points_xz, r, half_t, ch=1.2):
    """Rounded slab: hull of discs (axis y) at given xz points, chamfered edges."""
    parts = []
    for (x, z) in points_xz:
        parts.append(cyl_y(-half_t, half_t, r - ch, x, z))
        parts.append(cyl_y(-half_t + ch, half_t - ch, r, x, z))
    return hull(*parts)

# ---------- parts ----------
def make_base():
    z1 = OFF[1][2]  # 72.6
    foot = hull(cyl(0, 1.5, 48.5), cyl(1.5, 8.5, 50), cyl(8.5, 10, 48.5))
    ped = hull(cyl(9, 14, 34), cyl(20, z1 - 1.2, 29), cyl(z1 - 1.2, z1, 28))
    b = union(foot, ped)
    holes = []
    for a in np.radians([45, 135, 225, 315]):
        x, y = 42 * np.cos(a), 42 * np.sin(a)
        holes += [cyl(-1, 11, 2.25, x=x, y=y), cyl(6, 11, 4.4, x=x, y=y)]
    b = b - union(*holes)
    # underside recess (saves filament, keeps rim flat)
    b = b + shaft(ROLL[1]).translate([0, 0, z1])
    # zero mark (small notch) at +x on pedestal top
    b = b - box(26, 30, -0.8, 0.8, z1 - 3, z1 + 1)
    return b

def make_j1():
    p = 6.0; R = 18.0; zax = OFF[2][2]; ztop = 33.0
    body = hull(cyl(0, 1, 25), cyl(1, 31, 26), cyl(31, ztop, 24.5))
    prof = CS.circle(R, SEG).translate([0, zax]) + CS.square([2 * R, zax - 20]).translate([-R, 20])
    a, b = prong_plate(prof, p)
    slice_y = lambda m: m ^ box(-30, 30, -GAP / 2 - p, -GAP / 2, 24, ztop)
    sl1 = body ^ box(-30, 30, -GAP / 2 - p, -GAP / 2, 26, ztop)
    sl2 = body ^ box(-30, 30, GAP / 2, GAP / 2 + p, 26, ztop)
    pr = union(hull(a, sl1), hull(b, sl2))
    j = union(body, pr)
    j = j - clevis_bolt_cuts(zax, outer=GAP / 2 + p, cb_depth=4, nut_depth=3)
    j = j - socket_cut(ROLL[1], x_out=27)
    j = j - box(25.5, 30, -0.8, 0.8, -1, 3)   # zero mark matching base
    return j

def make_upper():
    L = OFF[3][2]  # 100
    s = chamfer_slab([(0, 0), (0, L)], 15, T / 2)
    s = s - cyl_y(-T, T, BOLT_HOLE_TONGUE / 2, 0, 0) - cyl_y(-T, T, BOLT_HOLE_TONGUE / 2, 0, L)
    # shallow decorative recess on both faces
    rec = hull(cyl_y(T / 2 - 0.8, T, 7, 0, 28), cyl_y(T / 2 - 0.8, T, 7, 0, L - 28))
    s = s - rec   # recess on +y face only (the -y face lies on the bed)
    return s

def make_j3():
    p = 6.0; R = 15.0; x4, z4 = OFF[4][0], OFF[4][2]  # -4, 47.8
    zb = 24.0
    prof = CS.circle(R, SEG) + CS.square([2 * R, zb + R]).translate([-R, -R])
    a, b = prong_plate(prof, p)
    half = GAP / 2 + p
    body = hull(cyl(zb, z4 - 1, half, x=x4), cyl(z4 - 1, z4, half - 1, x=x4))
    sl1 = body ^ box(-40, 40, -half, -GAP / 2, zb, zb + 6)
    sl2 = body ^ box(-40, 40, GAP / 2, half, zb, zb + 6)
    j = union(body, hull(a, sl1), hull(b, sl2))
    j = j - clevis_bolt_cuts(0, outer=half, cb_depth=4, nut_depth=3)
    j = j + shaft(ROLL[4]).translate([x4, 0, z4])
    return j

def make_j4():
    p = 5.0; R = 12.0; zax = OFF[5][2]; zf = zax - 22.0
    half = GAP / 2 + p
    body = hull(cyl(0, 1, 13), cyl(1, zf - 1, 14), cyl(zf - 1, zf, 13))
    prof = CS.circle(R, SEG).translate([0, zax]) + CS.square([2 * R, zax - zf + 4]).translate([-R, zf - 4])
    a, b = prong_plate(prof, p)
    sl1 = body ^ box(-30, 30, -half, -GAP / 2, zf - 6, zf)
    sl2 = body ^ box(-30, 30, GAP / 2, half, zf - 6, zf)
    j = union(body, hull(a, sl1), hull(b, sl2))
    j = j - clevis_bolt_cuts(zax, outer=half, cb_depth=3.5, nut_depth=3)
    j = j - socket_cut(ROLL[4], x_out=15)
    return j

ZI5 = 21.0  # J5/J6 interface plane in J5 frame (flange face at 28)
def make_j5():
    R = 12.0
    s = hull(cyl_y(-T / 2, T / 2, R - 1.2), cyl_y(-T / 2 + 1.2, T / 2 - 1.2, R),
             box(-R + 1.2, R - 1.2, -T / 2, T / 2, 0, ZI5), box(-R, R, -T / 2 + 1.2, T / 2 - 1.2, 0, ZI5),
             box(-R, R, -T / 2, T / 2, 0, ZI5 - 1.2))
    s = s - cyl_y(-T, T, BOLT_HOLE_TONGUE / 2)
    # socket for flange shaft, opening at top face, slot toward -x
    cut = socket_cut(ROLL[6], x_out=13).mirror([0, 0, 1]).translate([0, 0, ZI5])
    return s - cut

FL_T = 7.0
def make_flange():
    """J6 frame: flange face at z=0, back at z=-7, shaft going -z."""
    f = hull(cyl(-FL_T, -FL_T + 0.8, 13.2), cyl(-FL_T + 0.8, -0.8, 14), cyl(-0.8, 0, 13.2))
    f = f + shaft(ROLL[6]).mirror([0, 0, 1]).translate([0, 0, -FL_T])
    cuts = [cyl(-1.5, 1, 4.0)]                                 # Ø8 pilot recess, 1.5 deep
    for a in np.radians([45, 135, 225, 315]):
        cuts.append(cyl(-6, 1, 1.3, x=10 * np.cos(a), y=10 * np.sin(a)))   # M3 self-tap Ø2.6
    cuts.append(cyl(-4, 1, 1.55, x=10, y=0))                   # Ø3.1 locating pin hole
    cuts.append(box(13.2, 15, -0.6, 0.6, -FL_T - 1, 1))        # zero mark at +x
    return f - union(*cuts)

def make_adapter():
    """Expansion plate, same frame as flange face: occupies z in [0,5], back spigot & pin in z<0."""
    a = hull(cyl(0, 0.8, 21.2), cyl(0.8, 4.2, 22), cyl(4.2, 5, 21.2))
    a = a + cyl(-1.3, 0.01, 3.9) + cyl(-3.5, 0.01, 1.4, x=10, y=0)
    cuts = [cyl(-2, 6, 3.0)]
    for ang in np.radians([45, 135, 225, 315]):
        x, y = 10 * np.cos(ang), 10 * np.sin(ang)
        cuts += [cyl(-2, 6, 1.7, x=x, y=y), cyl(2.5, 6, 3.1, x=x, y=y)]   # M3 through + counterbore
    for ang in np.radians([0, 90, 180, 270]):
        cuts.append(cyl(-2, 6, 1.3, x=12.5 * np.cos(ang), y=12.5 * np.sin(ang)))  # M3 self-tap PCD25
    for ang in np.radians(np.arange(0, 360, 45) + 22.5):
        cuts.append(cyl(-2, 6, 1.3, x=17 * np.cos(ang), y=17 * np.sin(ang)))     # M3 self-tap PCD34
    return a - union(*cuts)

def build_parts():
    P = {}
    P['base'] = make_base(); P['j1_turret'] = make_j1(); P['j2_upper_arm'] = make_upper()
    P['j3_elbow'] = make_j3(); P['j4_forearm'] = make_j4(); P['j5_wrist'] = make_j5()
    P['j6_flange'] = make_flange(); P['adapter_plate'] = make_adapter()
    P['key_j1'] = key_part(ROLL[1], 27)
    P['key_j4'] = key_part(ROLL[4], 14, grip=2.0)
    P['key_j6'] = key_part(ROLL[6], 12, grip=1.0).mirror([0, 0, 1]).translate([0, 0, ZI5])
    return P
# which link frame each part lives in
FRAME = {'base': 0, 'j1_turret': 1, 'key_j1': 1, 'j2_upper_arm': 2, 'j3_elbow': 3, 'j4_forearm': 4,
         'key_j4': 4, 'j5_wrist': 5, 'key_j6': 5, 'j6_flange': 6, 'adapter_plate': 6}

def rot(axis, deg):
    t = np.radians(deg); c, s = np.cos(t), np.sin(t)
    if axis == 'z': return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    if axis == 'y': return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def fk(q):
    T = [np.eye(4)]
    for i in range(1, 7):
        A = np.eye(4); A[:3, 3] = OFF[i]; A[:3, :3] = rot(AXIS[i], q[i - 1])
        T.append(T[-1] @ A)
    return T
def place(P, q, names=None):
    Ts = fk(q); out = {}
    for n, m in P.items():
        if names and n not in names: continue
        Tm = Ts[FRAME[n]]
        out[n] = m.transform(Tm[:3, :].tolist())
    return out
