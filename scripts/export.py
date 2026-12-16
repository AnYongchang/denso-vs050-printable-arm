"""Export print-ready STL/3MF files, assemblies and a check report to the repository root."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen2, numpy as np, trimesh, json
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
P = gen2.build()
# print orientation (degrees about x, y, z)
ORIENT = {'base':[0,0,0],'j1':[0,0,0],'j2':[-90,0,0],'j3':[0,0,0],'j4':[0,0,0],'j5':[180,0,0],'j6_flange':[180,0,0],
          'adapter':[180,0,0],'key_j1':[0,0,0],'key_j4':[0,0,0],'key_j6':[0,0,0],'cap16':[0,0,0],'cap14':[0,0,0]}
FILE = {'base':'01_base','j1':'02_J1_turret','key_j1':'03_J1_key','j2':'04_J2_upper_arm','j3':'05_J3_elbow',
        'j4':'06_J4_forearm','key_j4':'07_J4_key','j5':'08_J5_wrist','j6_flange':'09_J6_flange','key_j6':'10_J6_key',
        'adapter':'11_tool_plate_optional','cap16':'12_hole_cap_16mm_optional_x2','cap14':'13_hole_cap_14mm_optional_x2'}
def tm(m):
    mm = m.to_mesh(); return trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=True)
os.makedirs(OUT + '/stl', exist_ok=True); os.makedirs(OUT + '/assembly', exist_ok=True)
info = {}; meshes = {}
for n, m in P.items():
    m2 = m.rotate(ORIENT[n]); bb = m2.bounding_box(); m2 = m2.translate([-(bb[0]+bb[3])/2, -(bb[1]+bb[4])/2, -bb[2]])
    t = tm(m2); meshes[n] = t; t.export(f"{OUT}/stl/{FILE[n]}.stl")
    nrm = t.face_normals; c = t.triangles_center; a = t.area_faces
    over = a[(nrm[:, 2] < -0.71) & (c[:, 2] > 0.3)].sum(); e = t.bounds[1] - t.bounds[0]
    info[n] = dict(file=FILE[n]+'.stl', watertight=bool(t.is_watertight), volume_cm3=round(t.volume/1000, 1),
                   size_mm=[round(x, 1) for x in e], fits_256mm_bed=bool((e <= 250).all()), needs_support=bool(over > 300))
scene = trimesh.Scene(); x = y = rowh = 0
for n in FILE:
    t = meshes[n].copy(); e = t.bounds[1] - t.bounds[0]
    if x + e[0] > 250: x = 0; y += rowh + 6; rowh = 0
    t.apply_translation([x - t.bounds[0][0], y - t.bounds[0][1], 0]); x += e[0] + 6; rowh = max(rowh, e[1])
    scene.add_geometry(t, node_name=FILE[n], geom_name=FILE[n])
scene.export(f"{OUT}/VS050_printable_arm_all_parts.3mf")
for tag, q in (('zero_pose', [0]*6), ('home_flange_down', [0, 0, 90, 0, 90, 0])):
    pl = gen2.place(P, q); allm = trimesh.util.concatenate([tm(m) for k, m in pl.items() if k != 'adapter'])
    allm.export(f"{OUT}/assembly/assembly_{tag}.stl"); b = allm.bounds
    info['assembly_' + tag] = [[round(v, 1) for v in b[0]], [round(v, 1) for v in b[1]]]
json.dump(info, open(OUT + '/check_report.json', 'w'), indent=1)
print(json.dumps(info))
