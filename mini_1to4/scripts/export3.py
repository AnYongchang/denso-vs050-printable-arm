import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'scripts'))
import gen3, numpy as np, trimesh, os, json
OUT=os.path.join(HERE,'..')
os.makedirs(OUT+'/stl',exist_ok=True)
P=gen3.build()
ORIENT={'base':[0,0,0],'j1':[0,0,0],'j2':[-90,0,0],'j3':[0,0,0],'j4':[0,0,0],'j5':[180,0,0],'j6_flange':[180,0,0],
        'adapter':[180,0,0],'key_j1':[0,0,0],'key_j4':[0,0,0],'key_j6':[0,0,0],'cap10':[0,0,0],'cap875':[0,0,0]}
FILE={'base':'01_base','j1':'02_J1_turret','key_j1':'03_J1_key','j2':'04_J2_upper_arm','j3':'05_J3_elbow',
      'j4':'06_J4_forearm','key_j4':'07_J4_key','j5':'08_J5_wrist','j6_flange':'09_J6_flange','key_j6':'10_J6_key',
      'adapter':'11_tool_plate_optional','cap10':'12_hole_cap_10mm_optional_x2','cap875':'13_hole_cap_8.75mm_optional_x2'}
def tm(m):
    mm=m.to_mesh(); return trimesh.Trimesh(np.asarray(mm.vert_properties)[:,:3],np.asarray(mm.tri_verts),process=True)
info={}; meshes={}
for n,m in P.items():
    m2=m.rotate(ORIENT[n]); bb=m2.bounding_box(); m2=m2.translate([-(bb[0]+bb[3])/2,-(bb[1]+bb[4])/2,-bb[2]])
    t=tm(m2); meshes[n]=t; t.export(f"{OUT}/stl/{FILE[n]}.stl")
    nrm=t.face_normals; c=t.triangles_center; a=t.area_faces
    over=a[(nrm[:,2]<-0.71)&(c[:,2]>0.3)].sum()
    bed=a[(nrm[:,2]<-0.95)&(c[:,2]<0.25)].sum()
    e=t.bounds[1]-t.bounds[0]
    info[n]=dict(file=FILE[n]+'.stl',watertight=bool(t.is_watertight),bodies=len(t.split(only_watertight=False)),
                 volume_cm3=round(t.volume/1000,2),size_mm=[round(x,1) for x in e],fits_P1S=bool((e<=250).all()),
                 bed_contact_mm2=round(float(bed),0),overhang_mm2=round(float(over),0),faces=len(t.faces))
scene=trimesh.Scene(); x=y=rowh=0
for n in FILE:
    t=meshes[n].copy(); e=t.bounds[1]-t.bounds[0]
    if x+e[0]>240: x=0; y+=rowh+6; rowh=0
    t.apply_translation([x+8-t.bounds[0][0],y+8-t.bounds[0][1],0]); x+=e[0]+6; rowh=max(rowh,e[1])
    scene.add_geometry(t,node_name=FILE[n],geom_name=FILE[n])
scene.export(f"{OUT}/VS050_mini_1to4_all_parts.3mf")
info['plate_extent_mm']=[round(v,1) for v in scene.bounds[1]]
for tag,q in (('zero',[0]*6),('home_flange_down',[0,0,90,0,90,0])):
    pl=gen3.place(P,q); allm=trimesh.util.concatenate([tm(m) for k,m in pl.items() if k!='adapter'])
    allm.export(f"{OUT}/assembly_{tag}.stl"); b=allm.bounds
    info['assembly_'+tag]=[[round(v,1) for v in b[0]],[round(v,1) for v in b[1]]]
info['total_volume_cm3']=round(sum(v['volume_cm3'] for k,v in info.items() if isinstance(v,dict) and 'volume_cm3' in v and not k.startswith('cap') and k!='adapter'),1)
json.dump(info,open(OUT+'/check_report.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(info,ensure_ascii=False,indent=0))
