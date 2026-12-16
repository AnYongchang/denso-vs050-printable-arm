import trimesh, numpy as np, manifold3d as mf
import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','third_party','denso_vs050')+os.sep
NAMES=['base_link','J1','J2','J3','J4','J5','J6']
def to_manifold(t):
    m=mf.Mesh(vert_properties=np.asarray(t.vertices,dtype=np.float32), tri_verts=np.asarray(t.faces,dtype=np.uint32))
    m.merge(); return mf.Manifold(m)
def cap_loops(b):
    """Close open boundary loops with a centroid fan."""
    if b.is_watertight: return b
    V=list(b.vertices); F=list(b.faces)
    path=b.outline()
    for ent in path.entities:
        loop=ent.points
        if loop[0]==loop[-1]: loop=loop[:-1]
        idx=[path.vertices_index[i] if hasattr(path,'vertices_index') else None for i in loop]
        P=path.vertices[loop]
        # map path vertices back to mesh vertex ids
        ids=[int(np.argmin(np.linalg.norm(b.vertices-p,axis=1))) for p in P]
        c=P.mean(0); ci=len(V); V.append(c)
        for k in range(len(ids)): F.append([ids[k], ids[(k+1)%len(ids)], ci])
    t=trimesh.Trimesh(np.array(V),np.array(F),process=True)
    trimesh.repair.fix_normals(t)
    return t
def load(name, scale=400.0):
    t=trimesh.load(D+name+'.obj',force='mesh',process=True); t.apply_scale(scale); t.merge_vertices(digits_vertex=4)
    parts=[]
    for b in t.split(only_watertight=False):
        if not b.is_watertight:
            b2=cap_loops(b)
            if not b2.is_watertight: b2=b.convex_hull
            b=b2
        if b.volume<0: b.invert()
        parts.append(to_manifold(b))
    return mf.Manifold.batch_boolean(parts, mf.OpType.Add)
if __name__=='__main__':
    for n in NAMES:
        M=load(n); print(n,M.status(),'vol',round(M.volume()/1000,1),'genus',M.genus(),np.round(M.bounding_box(),1))
