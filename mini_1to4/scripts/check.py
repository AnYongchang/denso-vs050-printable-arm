import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'scripts'))
import gen3, numpy as np, itertools, time, json, sys
t0=time.time(); P=gen3.build(); print('build',round(time.time()-t0,1),'s')
for n,m in P.items(): print(n, m.status(), round(m.volume()/1000,2), 'genus', m.genus(), np.round(m.bounding_box(),1))
names=[n for n in P if not n.startswith('cap')]
def coll(q,tol=0.3):
    pl=gen3.place(P,q); bad=[]
    for a,b in itertools.combinations(names,2):
        A,B=pl[a],pl[b]; ba,bb=A.bounding_box(),B.bounding_box()
        if any(ba[i]>bb[i+3] or bb[i]>ba[i+3] for i in range(3)): continue
        v=(A^B).volume()
        if v>tol: bad.append((a,b,round(v,2)))
    return bad
print('zero',coll([0]*6)); print('home',coll([0,0,90,0,90,0]))
import gen as G
for j in range(6):
    lims=G.REAL_LIM[j+1]; out=[]
    for sgn,lim in ((1,lims[1]),(-1,lims[0])):
        last=0; hit=None
        for a in np.arange(5,abs(lim)+0.1,5):
            q=[0]*6; q[j]=sgn*a; c=coll(q)
            if c: hit=c[:3]; break
            last=sgn*a
        out.append((float(last),hit))
    print('J%d'%(j+1),out, flush=True)
