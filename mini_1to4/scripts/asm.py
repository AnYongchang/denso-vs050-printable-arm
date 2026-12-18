import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'scripts'))
import gen3, gen as G, numpy as np, json
P=gen3.build(); cy=G.cyl_y; cyl=G.cyl
res={}
def overlap(A,B): 
    ba,bb=A.bounding_box(),B.bounding_box()
    if any(ba[i]>bb[i+3] or bb[i]>ba[i+3] for i in range(3)): return 0.0
    return (A^B).volume()
def sweep(par,chi,d,maxt=60,tol=0.3):
    w=0
    for t in np.arange(0.0,maxt,0.5):
        v=overlap(par,chi.translate((d*t).tolist()))
        if t>0: w=max(w,v)
        if w>tol: return False
        if t>5 and v==0 and t>np.linalg.norm(np.array(chi.bounding_box()[3:])-chi.bounding_box()[:3]): break
    return True
# roll joints: child pulled straight off along the joint axis (keys out)
q0=[0]*6; pl=gen3.place(P,q0)
for name,par,chi,d in (('J1','base','j1',[0,0,1]),('J4','j3','j4',[0,0,1]),('J6','j5','j6_flange',[0,0,1])):
    res[name]=sweep(pl[par],pl[chi],np.array(d,float))
# keys slide out along -x of their frame
for k,par in (('key_j1','j1'),('key_j4','j4'),('key_j6','j5')):
    res[k]=sweep(pl[par],pl[k],np.array([-1.0,0,0]))
# pitch joints: try child angles and directions in the xz plane of the parent joint frame
for j,par,chi in ((2,'j1','j2'),(3,'j2','j3'),(5,'j4','j5')):
    found=None
    for qa in range(0,181,15):
        for sgn in (1,-1):
            q=[0]*6; q[j-1]=sgn*qa; pl=gen3.place(P,q); T=gen3.fk(q)[j-1]
            for a in range(0,360,15):
                d=T[:3,:3]@np.array([np.cos(np.radians(a)),0,np.sin(np.radians(a))])
                if sweep(pl[par],pl[chi],d): found=(sgn*qa,a); break
            if found: break
        if found: break
    res['J%d'%j]=found
# bolts as solids: shank + head (+ nut) vs every part, at several joint angles
def bolt_solid(j):
    c=gen3.CLEVIS[j]; b=gen3.BOLT[j]
    if j in (2,3):
        h=gen3.M3; s=b['seat']
        return G.union(cy(s,s+b['L'],1.45), cy(s-h['head_h'],s,h['head_d']/2-0.05))
    h=gen3.M2; s=b['seat']
    return G.union(cy(s-b['L'],s,0.95), cy(s,s+h['head_h'],h['head_d']/2-0.05))
bolt_hits={}
for j,par,(x,z) in ((2,'j1',(0,gen3.OFF[2][2])),(3,'j2',(0,gen3.OFF[3][2])),(5,'j4',(0,gen3.OFF[5][2]))):
    hits=[]
    for qa in (-90,-45,0,45,90):
        q=[0]*6; q[j-1]=qa; pl=gen3.place(P,q); T=gen3.fk(q)[j-1]
        bs=bolt_solid(j).translate([x,0,z]).transform(T[:3,:].tolist())
        for n,m in pl.items():
            v=overlap(bs,m)
            if v>0.05: hits.append((qa,n,round(v,2)))
    bolt_hits[j]=hits
res['bolt_hits']=bolt_hits
# insertion path of each bolt: slide the bolt in from outside along its axis
ins={}
for j,par,(x,z),sgn in ((2,'j1',(0,gen3.OFF[2][2]),1),(3,'j2',(0,gen3.OFF[3][2]),1),(5,'j4',(0,gen3.OFF[5][2]),-1)):
    pl=gen3.place(P,[0]*6); T=gen3.fk([0]*6)[j-1]
    bs=bolt_solid(j).translate([x,0,z]).transform(T[:3,:].tolist())
    worst=0
    for t in np.arange(0,45,0.5):   # bolt pulled back opposite to its insertion direction
        b2=bs.translate([0,-sgn*t,0])
        for n,m in pl.items(): worst=max(worst,overlap(b2,m))
    ins[j]=round(worst,3)
res['bolt_insert_worst_overlap']=ins
res['bolts']=gen3.bolt_report()
print(json.dumps(res,indent=0,default=str))
json.dump(res,open(os.path.join(HERE,'..','assembly_check.json'),'w'),indent=1,default=str)
