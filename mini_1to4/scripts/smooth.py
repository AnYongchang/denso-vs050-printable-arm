"""Smooth the low-poly DENSO link meshes: rasterize -> signed distance -> gaussian -> marching cubes."""
import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'scripts'))
import numpy as np, manifold3d as mf, trimesh, os, realmesh
from scipy import ndimage
from matplotlib.path import Path
from skimage import measure
import fast_simplification as fs
CACHE=os.path.join(HERE,'..','cache'); os.makedirs(CACHE,exist_ok=True)
def raster(M, h, pad=3.0):
    bb=np.array(M.bounding_box()); lo=bb[:3]-pad; hi=bb[3:]+pad
    nx,ny,nz=np.ceil((hi-lo)/h).astype(int)+1
    xs=lo[0]+h*np.arange(nx); ys=lo[1]+h*np.arange(ny); zs=lo[2]+h*np.arange(nz)
    X,Y=np.meshgrid(xs,ys,indexing='ij'); pts=np.c_[X.ravel(),Y.ravel()]
    occ=np.zeros((nx,ny,nz),bool)
    for k,z in enumerate(zs):
        if z<=bb[2] or z>=bb[5]: continue
        polys=M.slice(z).to_polygons()
        if not polys: continue
        w=np.zeros(len(pts),int)
        for p in polys:
            p=np.asarray(p)
            if len(p)<3: continue
            a=0.5*np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])
            pb=Path(p); bx=(pts[:,0]>=p[:,0].min())&(pts[:,0]<=p[:,0].max())&(pts[:,1]>=p[:,1].min())&(pts[:,1]<=p[:,1].max())
            ins=np.zeros(len(pts),bool); ins[bx]=pb.contains_points(pts[bx])
            w+=np.sign(a).astype(int)*ins
        occ[:,:,k]=(w>0).reshape(nx,ny)
    return occ, lo
def smooth_mesh(name, scale, h=0.25, sigma=0.7, target_faces=60000):
    fn=f'{CACHE}/{name}_{scale:g}_{h:g}_{sigma:g}_t.stl'
    if os.path.exists(fn): return trimesh.load(fn)
    M=realmesh.load(name, scale)
    occ,lo=raster(M,h)
    sd=ndimage.distance_transform_edt(~occ)-ndimage.distance_transform_edt(occ)  # >0 outside (voxels)
    sd=ndimage.gaussian_filter(sd*h, sigma/h)
    v,f,_,_=measure.marching_cubes(sd,0.0,spacing=(h,h,h))
    v+=lo
    t=trimesh.Trimesh(v,f[:,::-1],process=True)
    if t.volume<0: t.invert()
    trimesh.smoothing.filter_taubin(t, lamb=0.5, nu=-0.53, iterations=15)
    if len(t.faces)>target_faces:
        v2,f2=fs.simplify(t.vertices.astype(np.float32),t.faces.astype(np.int32),target_count=target_faces)
        t=trimesh.Trimesh(v2,f2,process=True)
    t.export(fn); return t
def load(name, scale, **kw):
    t=smooth_mesh(name, scale, **kw)
    # keep largest bodies only (drop specks)
    m=mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
    return m
if __name__=='__main__':
    import time
    for n in realmesh.NAMES:
        t0=time.time(); t=smooth_mesh(n,250.0); m=load(n,250.0)
        print(n,len(t.faces),t.is_watertight,m.status(),round(m.volume()/1000,2),'vs',round(realmesh.load(n,250.0).volume()/1000,2),round(time.time()-t0,1),'s')
