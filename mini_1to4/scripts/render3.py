import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'scripts'))
import gen3, gen2, gen as G, realmesh, trimesh, numpy as np, matplotlib, os
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
OUT=os.path.join(HERE,'..','preview'); os.makedirs(OUT,exist_ok=True)
L=np.array([0.4,-0.6,0.7]); L/=np.linalg.norm(L)
COL={'base':(.35,.35,.4),'j1':(.95,.6,.2),'j2':(.95,.95,.95),'j3':(.95,.6,.2),'j4':(.95,.95,.95),'j5':(.95,.6,.2),
     'j6_flange':(.3,.6,.9),'adapter':(.3,.6,.9),'key_j1':(.9,.2,.2),'key_j4':(.9,.2,.2),'key_j6':(.9,.2,.2)}
def tm(m):
    mm=m.to_mesh(); return trimesh.Trimesh(np.asarray(mm.vert_properties)[:,:3],np.asarray(mm.tri_verts),process=True)
def draw(ax,meshes,cols,smooth=True):
    allv=[]
    for t,c in zip(meshes,cols):
        allv.append(t.vertices)
        if smooth:
            vn=t.vertex_normals[t.faces].mean(1); vn/=np.linalg.norm(vn,axis=1)[:,None]+1e-9
        else: vn=t.face_normals
        sh=0.32+0.68*np.clip(vn@L,0,1)
        ax.add_collection3d(Poly3DCollection(t.vertices[t.faces],facecolors=np.clip(np.array(c)*sh[:,None],0,1),edgecolors='none'))
    return np.vstack(allv)
def setax(ax,lo,hi,az,el,title):
    c=(lo+hi)/2; r=(hi-lo).max()/2
    ax.set_xlim(c[0]-r,c[0]+r); ax.set_ylim(c[1]-r,c[1]+r); ax.set_zlim(c[2]-r,c[2]+r)
    ax.set_box_aspect((1,1,1)); ax.view_init(el,az); ax.set_axis_off(); ax.set_title(title)
P3=gen3.build(); P2=gen2.build()
def arm(P,mod,q,adapter=False):
    pl=mod.place(P,q); ks=[k for k in pl if adapter or k!='adapter']
    return [tm(pl[k]) for k in ks],[COL[k] for k in ks]
H=[0,0,90,0,90,0]
# 1) size comparison, same scale
fig=plt.figure(figsize=(12,7),dpi=110)
a1=fig.add_subplot(1,2,1,projection='3d'); a2=fig.add_subplot(1,2,2,projection='3d')
m2,c2=arm(P2,gen2,H); m3,c3=arm(P3,gen3,H)
v2=draw(a1,m2,c2,smooth=False); v3=draw(a2,m3,c3)
lo,hi=v2.min(0),v2.max(0)
setax(a1,lo,hi,-55,15,'Previous 1:2.5 (266 mm, faceted)')
c=(lo+hi)/2; r=(hi-lo).max()/2
lo3=v3.min(0); # put both on same ground and same box size
a2.set_xlim(c[0]-r,c[0]+r); a2.set_ylim(c[1]-r,c[1]+r); a2.set_zlim(lo[2],lo[2]+2*r); a2.set_box_aspect((1,1,1)); a2.view_init(15,-55); a2.set_axis_off()
a2.set_title('New 1:4 (167 mm, smoothed), same scale')
fig.suptitle('Home pose, flange down'); fig.savefig(f'{OUT}/size_old_vs_new.png',bbox_inches='tight'); plt.close(fig)
# 2) surface close-up: faceted vs smooth links (same 1:4 size)
names=['base_link','J2','J4','J5']
fig=plt.figure(figsize=(16,8.5),dpi=100)
for i,n in enumerate(names):
    old=tm(realmesh.load(n,250.)); new=gen3.load_links()[n]; new=tm(new)
    for r,(t,sm,lab) in enumerate(((old,False,'before'),(new,True,'after'))):
        ax=fig.add_subplot(2,4,r*4+i+1,projection='3d'); v=draw(ax,[t],[(.93,.93,.93)],smooth=sm)
        setax(ax,v.min(0),v.max(0),-55,20,f'{n} {lab}')
fig.suptitle('Surface: original low-poly mesh (top) vs smoothed (bottom)')
fig.savefig(f'{OUT}/surface_before_after.png',bbox_inches='tight'); plt.close(fig)
# 3) real vs new at three poses
D=os.path.join(HERE,'..','..','third_party','denso_vs050')+os.sep
R={n:trimesh.load(D+n+'.obj',force='mesh') for n in realmesh.NAMES}
for t in R.values(): t.apply_scale(250.)
def real(q):
    Ts=gen3.fk(q); out=[]
    for i,n in enumerate(realmesh.NAMES):
        t=R[n].copy(); t.apply_transform(Ts[i]); out.append(t)
    return out,[(.9,.9,.9)]*7
for q,fn,title,az in ((H,'compare_home_flange_down.png','Home pose, flange down (~167 mm tall)',-55),
                      ([0]*6,'compare_zero_pose.png','Zero pose (all joints 0)',-20),
                      ([30,35,70,0,-60,0],'compare_moved_pose.png','A moved pose',-60)):
    fig=plt.figure(figsize=(12,6.5),dpi=110); axs=[fig.add_subplot(1,2,i+1,projection='3d') for i in range(2)]
    vs=[draw(axs[0],*real(q),smooth=False), draw(axs[1],*arm(P3,gen3,q))]
    v=np.vstack(vs)
    for ax,t in zip(axs,['Real DENSO VS-050 (repo mesh, 1:4)','Printable 1:4 smooth version']): setax(ax,v.min(0),v.max(0),az,18,t)
    fig.suptitle(title); fig.savefig(f'{OUT}/{fn}',bbox_inches='tight'); plt.close(fig)
# 4) print layout
fig=plt.figure(figsize=(10,7),dpi=110); ax=fig.add_subplot(111,projection='3d')
sc=trimesh.load(os.path.join(HERE,'..','VS050_mini_1to4_all_parts.3mf'))
ms=list(sc.geometry.values()); draw(ax,ms,[(.95,.6,.2)]*len(ms))
ax.set_xlim(0,256); ax.set_ylim(0,256); ax.set_zlim(0,256); ax.set_box_aspect((1,1,1)); ax.view_init(35,-60)
ax.set_title('All parts in print orientation: fits on one P1S plate'); xx=[0,256,256,0,0]; yy=[0,0,256,256,0]; ax.plot(xx,yy,[0]*5,'k-',lw=.8)
fig.savefig(f'{OUT}/print_layout.png',bbox_inches='tight'); plt.close(fig)
print(os.listdir(OUT))
