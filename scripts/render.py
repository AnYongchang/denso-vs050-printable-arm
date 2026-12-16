import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen as G, gen2, trimesh, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); OUT=ROOT+'/preview'; os.makedirs(OUT,exist_ok=True)
D=ROOT+'/third_party/denso_vs050/'
names=['base_link','J1','J2','J3','J4','J5','J6']
R={n:trimesh.load(D+n+'.obj',force='mesh') for n in names}
for t in R.values(): t.apply_scale(1000/2.5)
P=gen2.build()
def tm(m):
    mm=m.to_mesh(); return trimesh.Trimesh(np.asarray(mm.vert_properties)[:,:3],np.asarray(mm.tri_verts),process=False)
L=np.array([0.4,-0.6,0.7]); L/=np.linalg.norm(L)
COL={'base':(.35,.35,.4),'j1':(.95,.6,.2),'j2':(.95,.95,.95),'j3':(.95,.6,.2),'j4':(.95,.95,.95),'j5':(.95,.6,.2),
     'j6_flange':(.3,.6,.9),'adapter':(.3,.6,.9),'key_j1':(.9,.2,.2),'key_j4':(.9,.2,.2),'key_j6':(.9,.2,.2)}
def draw(ax,meshes,cols):
    allv=[]
    for t,c in zip(meshes,cols):
        allv.append(t.vertices); sh=0.35+0.65*np.clip(t.face_normals@L,0,1)
        ax.add_collection3d(Poly3DCollection(t.vertices[t.faces],facecolors=np.clip(np.array(c)*sh[:,None],0,1),edgecolors='none'))
    return np.vstack(allv)
def real(q):
    Ts=G.fk(q); out=[]
    for i,n in enumerate(names):
        t=R[n].copy(); t.apply_transform(Ts[i]); out.append(t)
    return out,[(.9,.9,.9)]*7
def mine(q,adapter=False):
    pl=gen2.place(P,q); ks=[k for k in pl if adapter or k!='adapter']
    return [tm(pl[k]) for k in ks],[COL[k] for k in ks]
def pair(q,fn,title,az,el=18,adapter=False):
    fig=plt.figure(figsize=(12,6.5),dpi=110)
    sets=[real(q),mine(q,adapter)]; vs=[]
    axs=[fig.add_subplot(1,2,i+1,projection='3d') for i in range(2)]
    for ax,(m,c) in zip(axs,sets): vs.append(draw(ax,m,c))
    v=np.vstack(vs); lo,hi=v.min(0),v.max(0); cc=(lo+hi)/2; r=(hi-lo).max()/2
    for ax,t in zip(axs,['Real DENSO VS-050 (repo mesh, 1:2.5)','Printable version']):
        ax.set_xlim(cc[0]-r,cc[0]+r); ax.set_ylim(cc[1]-r,cc[1]+r); ax.set_zlim(cc[2]-r,cc[2]+r)
        ax.set_box_aspect((1,1,1)); ax.view_init(el,az); ax.set_axis_off(); ax.set_title(t)
    fig.suptitle(title); fig.savefig(f'{OUT}/{fn}',bbox_inches='tight'); plt.close(fig); print(fn)
pair([0,0,90,0,90,0],'compare_home_flange_down.png','Home pose, flange down (~266 mm tall)',-55)
pair([0,0,0,0,0,0],'compare_zero_pose.png','Zero pose (all joints 0)',-20)
pair([30,35,70,0,-60,0],'compare_moved_pose.png','A moved pose',-60)
# print layout
fig=plt.figure(figsize=(10,7),dpi=110); ax=fig.add_subplot(111,projection='3d')
sc=trimesh.load(ROOT+'/VS050_printable_arm_all_parts.3mf')
ms=list(sc.geometry.values()); v=draw(ax,ms,[(.95,.6,.2)]*len(ms))
ax.set_xlim(0,256); ax.set_ylim(0,256); ax.set_zlim(0,256); ax.set_box_aspect((1,1,1)); ax.view_init(35,-60)
ax.set_title('All parts in print orientation (use Auto-arrange: about 2 plates)')
xx=[0,256,256,0,0]; yy=[0,0,256,256,0]; ax.plot(xx,yy,[0]*5,'k-',lw=.8)
fig.savefig(f'{OUT}/print_layout.png',bbox_inches='tight'); print(v.max(0))
