import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen2, gen as G, numpy as np, itertools, sys
P=gen2.build()
for n,m in P.items(): print(n, m.status(), round(m.volume()/1000,1), 'genus', m.genus(), np.round(m.bounding_box(),1))
names=[n for n in P if not n.startswith('cap')]
def coll(q,tol=0.5):
    pl=gen2.place(P,q); bad=[]
    for a,b in itertools.combinations(names,2):
        A,B=pl[a],pl[b]; ba,bb=A.bounding_box(),B.bounding_box()
        if any(ba[i]>bb[i+3] or bb[i]>ba[i+3] for i in range(3)): continue
        v=(A^B).volume()
        if v>tol: bad.append((a,b,round(v,1)))
    return bad
print('zero',coll([0]*6)); print('home',coll([0,0,90,0,90,0]))
for j in range(6):
    lims=G.REAL_LIM[j+1]; out=[]
    for sgn,lim in ((1,lims[1]),(-1,lims[0])):
        last=0; hit=None
        for a in np.arange(5,abs(lim)+0.1,5):
            q=[0]*6; q[j]=sgn*a; c=coll(q)
            if c: hit=c[:3]; break
            last=sgn*a
        out.append((float(last),hit))
    print('J%d'%(j+1),out)
