import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'scripts'))
import gen3, gen as G, raster, numpy as np, trimesh, manifold3d as mf, os, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
plt.rcParams['font.family']='WenQuanYi Zen Hei'; plt.rcParams['pdf.fonttype']=42
OUT=os.path.join(HERE,'..','assembly_guide'); os.makedirs(OUT,exist_ok=True)
P=gen3.build(); T0=gen3.fk([0]*6)
def tm(m):
    mm=m.to_mesh(); return trimesh.Trimesh(np.asarray(mm.vert_properties)[:,:3],np.asarray(mm.tri_verts),process=True)
SIMP={}
def part(name, off_local=(0,0,0)):
    """placed (zero pose) mesh of part, optionally shifted along a direction given in its own frame."""
    if name not in SIMP: SIMP[name]=raster.simplify(tm(P[name]),14000)
    Tf=T0[gen3.FRAME[name]].copy(); t=SIMP[name].copy(); t.apply_transform(Tf)
    t.apply_translation(Tf[:3,:3]@np.array(off_local,float)); return t
def hw(m, frame, off_local=(0,0,0)):
    Tf=T0[frame]; t=tm(m); t.apply_transform(Tf); t.apply_translation(Tf[:3,:3]@np.array(off_local,float)); return t
cy=G.cyl_y
def bolt_m(j):
    b=gen3.BOLT[j]; h=gen3.M3 if b['size']=='M3' else gen3.M2; s=b['seat']; r=h['head_d']/2; z=gen3.OFF[j][2]
    if j in (2,3):
        m=G.union(cy(s,s+b['L'],h['hole']/2-0.2,0,z), cy(s-h['head_h'],s,r,0,z))-G.hexprism_y(s-h['head_h']-1,s-h['head_h']+1.2,r*0.45,0,z)
    else:
        m=G.union(cy(s-b['L'],s,h['hole']/2-0.2,0,z), cy(s,s+h['head_h'],r,0,z))-G.hexprism_y(s+h['head_h']-1.0,s+h['head_h']+1,r*0.45,0,z)
    return m
def nut_m(j):
    c=gen3.CLEVIS[j]; b=gen3.BOLT[j]; h=gen3.M3 if b['size']=='M3' else gen3.M2; z=gen3.OFF[j][2]
    y0=c['g'][1]+gen3.FLOOR if j in (2,3) else c['g'][0]-1.0-h['nut_h']
    return G.hexprism_y(y0,y0+h['nut_h'],h['nut_rc']-0.15,0,z)-cy(y0-1,y0+h['nut_h']+1,h['hole']/2-0.1,0,z)
DONE=(.80,.80,.82); NEW=(.98,.58,.18); KEY=(.90,.20,.20); HW=(.55,.62,.72); BLUE=(.30,.60,.90)
def centroid(t): return t.bounds.mean(0)
def panel(fig, rect, scene, labels, arrows, bounds_meshes, W, H, subtitle=None, box=None):
    if box is None:
        b=np.vstack([scene.proj(t.vertices) for t in bounds_meshes]); lo,hi=b.min(0),b.max(0)
    else:
        b=scene.proj(np.array([[x,y,z] for x in box[0] for y in box[1] for z in box[2]])); lo,hi=b.min(0),b.max(0)
    img=scene.render(W,H,pad=0.08,bounds=(lo,hi))
    ax=fig.add_axes(rect); ax.imshow(img); ax.set_axis_off()
    if subtitle: ax.set_title(subtitle,fontsize=16,loc='left')
    for (p0,p1) in arrows:
        a=scene.to_px(p0)[0]; c=scene.to_px(p1)[0]
        ax.annotate('',xy=c,xytext=a,arrowprops=dict(arrowstyle='-|>',lw=3,color='#1f5fbf',mutation_scale=26))
    for (txt,p,dx,dy) in labels:
        q=scene.to_px(p)[0]
        ax.annotate(txt,xy=q,xytext=(q[0]+dx,q[1]+dy),fontsize=16,color='#222',
                    bbox=dict(boxstyle='round,pad=0.3',fc='white',ec='#888',lw=1),
                    arrowprops=dict(arrowstyle='-',color='#555',lw=1.2))
    if box is not None: ax.add_patch(plt.Rectangle((0,0),W-1,H-1,fill=False,ec='#999',lw=1))
    return ax
def draw(scene, fn, title, notes, labels, arrows, bounds_meshes, W=1400, H=1050, inset=None, box=None):
    FW=14.0; top=1.9
    if inset:
        ph=FW*0.6*H/W; ih=FW*0.4*inset['H']/inset['W']; FH=max(ph,ih+0.4)+top
        main_rect=[0.0,0.0,0.6,ph/FH]; in_rect=[0.6,0.0,0.4,ih/FH]
    else:
        ph=FW*0.86*H/W; FH=ph+top; main_rect=[0.07,0.0,0.86,ph/FH]
    fig=plt.figure(figsize=(FW,FH),dpi=100)
    fig.text(0.02,1-0.25/FH,title,fontsize=24,weight='bold',va='top')
    fig.text(0.02,1-0.85/FH,notes,fontsize=15.5,va='top',linespacing=1.6,color='#222')
    panel(fig,main_rect,scene,labels,arrows,bounds_meshes,W,H,box=box)
    if inset: panel(fig,in_rect,**inset)
    fig.savefig(f'{OUT}/{fn}',bbox_inches='tight'); plt.close(fig); print(fn)
O=gen3.OFF
def placed(n,off=(0,0,0)): return part(n,off)
def jbox(p,r=(18,18,18)): return [(p[0]-r[0],p[0]+r[0]),(p[1]-r[1],p[1]+r[1]),(p[2]-r[2],p[2]+r[2])]
z1=O[1][2]
# ---- step 1
s=raster.Scene(-60,18)
base=part('base'); j1=part('j1',(0,0,28)); k1=part('key_j1',(-40,0,28)); k1_in=part('key_j1',(0,0,28))
for t,c in ((base,DONE),(j1,NEW),(k1,KEY)): s.add(t,c)
kz=k1.bounds.mean(0)[2]
si=raster.Scene(-75,55)
for t,c in ((part('base'),DONE),(part('j1'),NEW),(part('key_j1',(-14,0,0)),KEY)): si.add(t,c)
kc=part('key_j1').bounds.mean(0)
draw(s,'02_step1_base_J1.png','步骤 1：J1 旋转座装到底座上',
 '① 把 02 J1 旋转座从上往下套到 01 底座的圆轴上，压到底。\n② 把 03 卡销（红色 U 形片）平着推进 J1 侧面的扁槽，U 口朝里，一直推到底。\n   卡销不用螺丝：它卡住轴上的细颈，J1 就拔不出来，但仍能转（原理见“卡销原理”图）。露在外面的一截是拆的时候捏的。',
 [('01 底座',centroid(base),-280,60),('02 J1 旋转座',centroid(j1),170,-60),('03 J1 卡销\nU 口朝里',centroid(k1),-260,-110)],
 [((0,0,z1+62),(0,0,z1+34)),(centroid(k1)+np.array([6,0,0]),centroid(k1)+np.array([26,0,0]))],
 [base,j1,k1],
 inset=dict(scene=si,labels=[('卡销推到这里',kc+np.array([-14,0,0]),-60,-140)],arrows=[(kc+np.array([-30,0,0]),kc+np.array([-16,0,0]))],
            bounds_meshes=None,W=900,H=900,subtitle='放大：卡销从侧面的扁槽推进去',box=jbox(np.array([-10,0,z1+4]),(24,24,16))))
# ---- pin principle
def cutm(t,box):
    m=mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
    return tm(m^box)
full=lambda n: (lambda tt:(tt.apply_transform(T0[gen3.FRAME[n]]),tt)[1])(tm(P[n]))
pr=gen3.ROLL[1]; zg=z1+pr['tp']+pr['hk']/2
halfy=G.box(-200,200,0,200,-50,400)
s=raster.Scene(-90,8)
for n,c in (('base',(.62,.62,.66)),('j1',NEW),('key_j1',KEY)): s.add(cutm(full(n),halfy),c)
below=G.box(-200,200,-200,200,-50,zg)
st=raster.Scene(-90,89)
for n,c in (('base',(.62,.62,.66)),('j1',NEW),('key_j1',KEY)): st.add(cutm(full(n),below),c)
draw(s,'01_how_the_keys_work.png','卡销原理（03 / 07 / 10 三个卡销都一样）',
 '左图：从中间竖着剖开。底座的圆轴上有一圈细颈，J1 套上去后，红色 U 形卡销从侧面推进来夹住这圈细颈。\n右图：从上往下看卡销那一层，U 口正好包住细颈。\n轴头比 U 口大，所以 J1 拔不出来；U 口比细颈略松，所以 J1 照样能转。卡销被 J1 的扁槽上下夹住，不需要螺丝，也不用胶水。',
 [('轴头（比 U 口宽）',(0,0,z1+pr['tp']+pr['hk']+1.5),40,-230),('细颈',(1.5,0,zg),220,40),('03 卡销',(-15,0,zg),-120,-170),('01 底座的轴',(0,0,z1-2),-260,150),('02 J1',(12,0,z1+14),120,-120)],
 [],None,W=900,H=900,box=jbox(np.array([-4,0,z1+6]),(26,26,16)),
 inset=dict(scene=st,labels=[('细颈（剖面）',(0,0,zg),150,-170),('03 卡销（U 口包住细颈）',(-12,0,zg),-140,190),('拆的时候往这边拉',(-30,0,zg),-40,-150)],
            arrows=[((-20,0,zg+3),(-34,0,zg+3))],bounds_meshes=None,W=900,H=900,subtitle='从上往下看卡销那一层',box=jbox(np.array([-8,0,zg]),(24,24,2))))
# ---- step 2
def nut_inset(j,parent,child,frame,nut_off,title):
    si=raster.Scene(60,22)
    for n,c in ((parent,DONE),(child,NEW)): si.add(part(n),c)
    nt=hw(nut_m(j),frame,(0,nut_off,0)); si.add(nt,HW)
    pj=T0[frame][:3,3]+np.array([0,0,O[j][2]])
    return dict(scene=si,labels=[('防松螺母放进六角槽',centroid(nt),-40,-160)],arrows=[(centroid(nt)+np.array([0,4,0]),centroid(nt)+np.array([0,-nut_off+6,0]))],
                bounds_meshes=None,W=900,H=900,subtitle=title,box=jbox(pj,(16,22,16)))
s=raster.Scene(-60,18)
for n in ('base','j1','key_j1'): s.add(part(n),DONE)
j2=part('j2',(40,0,0)); b2=hw(bolt_m(2),1,(0,-45,0)); s.add(j2,NEW); s.add(b2,HW)
p2=T0[1][:3,3]+np.array([0,0,O[2][2]])
draw(s,'03_step2_J2.png','步骤 2：J2 大臂装进 J1 两耳之间',
 '① 把 04 J2 大臂下端的圆头从前面推进 J1 两耳之间，让孔对齐。\n② M3×40 螺丝从左图这一侧（深沉孔那面）穿过去。\n③ 背面的六角槽里放 M3 尼龙防松螺母（右图），拧到大臂用手能掰动、松手不往下掉。',
 [('04 J2 大臂',centroid(j2),150,-80),('M3×40 螺丝',centroid(b2),-250,-60),('02 J1',p2+np.array([0,0,-14]),-280,150)],
 [(centroid(j2)+np.array([12,0,-30]),centroid(j2)+np.array([-20,0,-30])),(p2+np.array([0,-66,0]),p2+np.array([0,-50,0]))],
 [part('j1'),j2,b2],inset=nut_inset(2,'j1','j2',1,18,'背面：放 M3 防松螺母'))
# ---- step 3
s=raster.Scene(-60,18)
for n in ('j1','key_j1','j2'): s.add(part(n),DONE)
d3=np.array([np.cos(np.radians(15)),0,np.sin(np.radians(15))])*38
j3=part('j3',d3); b3=hw(bolt_m(3),2,(0,-40,0)); s.add(j3,NEW); s.add(b3,HW)
p3=T0[2][:3,3]+np.array([0,0,O[3][2]])
draw(s,'04_step3_J3.png','步骤 3：J3 肘部装到 J2 前端',
 '① 把 05 J3 肘部从侧前方斜着推进 J2 上端的两耳之间，孔对齐。\n② M3×35 螺丝从左图这一侧穿入，背面的六角槽放 M3 尼龙防松螺母（右图），拧到合适松紧。\n   J3 顶上那根圆轴是下一步装 J4 用的。',
 [('05 J3 肘部',centroid(j3),150,-40),('M3×35 螺丝',centroid(b3),-250,-60),('04 J2',p3+np.array([0,0,-30]),-260,150)],
 [(centroid(j3)+np.array([8,0,-8]),centroid(j3)-d3*0.7+np.array([8,0,-8])),(p3+np.array([0,-60,0]),p3+np.array([0,-46,0]))],
 [part('j2'),j3,b3],inset=nut_inset(3,'j2','j3',2,16,'背面：放 M3 防松螺母'))
# ---- step 4
s=raster.Scene(-60,18)
for n in ('j2','j3'): s.add(part(n),DONE)
j4=part('j4',(0,0,28)); k4=part('key_j4',(-30,0,28)); s.add(j4,NEW); s.add(k4,KEY)
p4=T0[4][:3,3]
draw(s,'05_step4_J4.png','步骤 4：J4 小臂套到 J3 的轴上',
 '① 把 06 J4 小臂从上往下套到 J3 顶上的圆轴上，压到底。\n② 把 07 卡销（红色 U 形片）平着推进 J4 侧面的扁槽，U 口朝里，推到底。和步骤 1 一样，不用螺丝。',
 [('06 J4 小臂',centroid(j4),160,-60),('07 J4 卡销\nU 口朝里',centroid(k4),-250,-100),('05 J3 顶上的轴',p4+np.array([0,0,4]),-320,150)],
 [(p4+np.array([0,0,74]),p4+np.array([0,0,52])),(centroid(k4)+np.array([5,0,0]),centroid(k4)+np.array([20,0,0]))],
 [part('j3'),j4,k4])
# ---- step 5
s=raster.Scene(-60,18)
for n in ('j3','j4','key_j4'): s.add(part(n),DONE)
j5=part('j5',(30,0,0)); n5=hw(nut_m(5),4,(0,-16,0)); s.add(j5,NEW); s.add(n5,HW)
p5=T0[4][:3,3]+np.array([0,0,O[5][2]])
si=raster.Scene(60,22)
for n,c in (('j4',DONE),('j5',NEW)): si.add(part(n),c)
b5=hw(bolt_m(5),4,(0,20,0)); si.add(b5,HW)
draw(s,'06_step5_J5.png','步骤 5：J5 腕部装进 J4 前端',
 '① 把 08 J5 腕部从前面推进 J4 上端的两耳之间，孔对齐。\n② 从背面的大孔放进 M2×16 螺丝（右图），螺丝头会沉进 J5 里面。\n③ 左图这一侧的六角槽里放 M2 尼龙防松螺母，用内六角扳手从大孔里拧到合适松紧。',
 [('08 J5 腕部',centroid(j5),130,-80),('M2 防松螺母\n放进六角槽',centroid(n5),-260,-80),('06 J4',p5+np.array([0,0,-20]),-260,150)],
 [(centroid(j5)+np.array([10,0,0]),centroid(j5)+np.array([-14,0,0])),(centroid(n5)+np.array([0,-4,0]),centroid(n5)+np.array([0,10,0]))],
 [part('j4'),j5,n5],
 inset=dict(scene=si,labels=[('M2×16 螺丝\n从大孔放入',centroid(b5),-60,-170)],arrows=[(centroid(b5)+np.array([0,10,0]),centroid(b5)+np.array([0,-10,0]))],
            bounds_meshes=None,W=900,H=900,subtitle='背面：螺丝从大孔放进去',box=jbox(p5,(14,24,14))))
# ---- step 6
s=raster.Scene(-60,22)
for n in ('j4','j5'): s.add(part(n),DONE)
fl=part('j6_flange',(0,0,18)); k6=part('key_j6',(-22,0,18)); ad=part('adapter',(0,0,38))
s.add(fl,BLUE); s.add(k6,KEY); s.add(ad,(.55,.80,.95))
p6=T0[6][:3,3]
draw(s,'07_step6_flange.png','步骤 6：J6 法兰和扩展板',
 '① 把 09 J6 法兰的轴插进 J5 顶上的孔，压到底。\n② 把 10 卡销（红色 U 形片）平着推进 J5 侧面的扁槽，卡住法兰轴颈。\n③ 要装末端时，再用 4 颗 M2 自攻螺丝把 11 扩展板固定在法兰上；外圈 8 孔、内圈 4 孔留给你的末端执行器。',
 [('09 J6 法兰',centroid(fl),170,20),('10 J6 卡销\nU 口朝里',centroid(k6),-250,-60),('11 扩展板（可选）',centroid(ad),150,-70),('08 J5',p6+np.array([0,0,-12]),-260,150)],
 [(p6+np.array([0,0,30]),p6+np.array([0,0,17])),(centroid(k6)+np.array([4,0,0]),centroid(k6)+np.array([14,0,0]))],
 [part('j5'),fl,k6,ad])
# ---- overview
s=raster.Scene(-60,15)
cols={'base':(.35,.35,.4),'j1':NEW,'j2':(.93,.93,.93),'j3':NEW,'j4':(.93,.93,.93),'j5':NEW,'j6_flange':BLUE,'key_j1':KEY,'key_j4':KEY,'key_j6':KEY}
Ts=gen3.fk([0,0,90,0,90,0]); allm=[]
for n,c in cols.items():
    t=SIMP.get(n) or raster.simplify(tm(P[n]),14000); t=t.copy(); t.apply_transform(Ts[gen3.FRAME[n]]); s.add(t,c); allm.append((n,t))
def anchor(n,t):
    if n=='j6_flange':
        v=t.vertices; return v[v[:,2]<v[:,2].min()+2].mean(0)
    if not n.startswith('key'): return centroid(t)
    t0=SIMP.get(n) or raster.simplify(tm(P[n]),14000)
    v=t0.vertices; sel=v[v[:,0]<v[:,0].min()+1.5].mean(0)
    return (Ts[gen3.FRAME[n]]@np.append(sel,1))[:3]
lab={'base':'01 底座','j1':'02 J1','key_j1':'03 卡销','j2':'04 J2','j3':'05 J3','j4':'06 J4','key_j4':'07 卡销','j5':'08 J5','j6_flange':'09 法兰','key_j6':'10 卡销'}
off={'base':(-220,40),'j1':(-240,0),'key_j1':(-220,-60),'j2':(-260,-80),'j3':(180,60),'j4':(150,-140),'key_j4':(-300,-60),'j5':(170,-40),'j6_flange':(200,60),'key_j6':(120,170)}
draw(s,'00_overview_part_numbers.png','组装完成（末端朝下姿态，高约 167 mm）',
 '编号对应 stl 文件名开头的数字。红色的是三个卡销（03 / 07 / 10），各卡在一根轴的细颈上。\n螺丝：J2 用 M3×40，J3 用 M3×35，J5 用 M2×16，各配一个尼龙防松螺母。',
 [(lab[n],anchor(n,t),*off[n]) for n,t in allm],[],[t for _,t in allm],W=1200,H=1150)

# combine into one PDF (overview, keys, steps 1-6)
from PIL import Image
pages=sorted(f for f in os.listdir(OUT) if f.endswith('.png'))
ims=[Image.open(os.path.join(OUT,f)).convert('RGB') for f in pages]
ims[0].save(os.path.join(OUT,'assembly_guide_zh.pdf'),save_all=True,append_images=ims[1:],resolution=150)
print('assembly_guide_zh.pdf')
