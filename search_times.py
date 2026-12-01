# PAPER ITEMS: Section 6.1 (the semi-infinite LP search for the times). NOT part of the proof. Usage:
# python3 search_times.py Q T MESH  (e.g. 9 100 0.01); writes sol_qQ.npy, which export_times.py turns into
# times/times_qQ.txt. Needs numpy and scipy.
import numpy as np, time, sys
from scipy.optimize import linprog
from uam_certificate import frequency_classes
def problem(q):
    N=q-1; th=2*np.cos(np.arange(0,q+1)*np.pi/q)
    cls=frequency_classes(q)
    items=[]
    for key,(par,pairs) in cls.items():
        a,b=pairs[0]
        assert len(par)==1
        items.append((th[a]-th[b], pairs[0], -1.0/N if (b-a)%2==0 else 0.0))
    items.sort(key=lambda z:z[0])
    D=np.array([z[0] for z in items]); tgt=np.array([z[2] for z in items])
    return D,tgt,[z[1] for z in items]
def colgen(q,T=300.0,h=0.02,init=None,maxit=400,seed=0,verbose=True):
    D,tgt,reps=problem(q); R=len(D)
    rng=np.random.default_rng(seed)
    grid=np.round(np.arange(1,int(T/h))*h,10)
    cols=list(np.round(rng.uniform(0.5,T,size=2*R)/h)*h) if init is None else list(init)
    t0=time.time()
    for it in range(maxit):
        ts=np.array(cols); Y=np.cos(np.outer(D,ts))      # R x K
        K=len(ts)
        # vars: w(K), s+(R), s-(R)
        c=np.concatenate([np.zeros(K),np.ones(2*R)])
        Aeq=np.zeros((R+1,K+2*R)); Aeq[:R,:K]=Y; Aeq[:R,K:K+R]=np.eye(R); Aeq[:R,K+R:]=-np.eye(R); Aeq[R,:K]=1
        beq=np.concatenate([tgt,[1.0]])
        res=linprog(c,A_eq=Aeq,b_eq=beq,bounds=(0,None),method='highs')
        obj=res.fun; pi=res.eqlin.marginals
        # reduced cost of new column: -(pi[:R].Y(t)+pi[R])
        # evaluate pricing on grid in chunks
        best=[]
        G=np.empty(len(grid))
        for s in range(0,len(grid),20000):
            tt=grid[s:s+20000]
            G[s:s+20000]=pi[:R]@np.cos(np.outer(D,tt))+pi[R]
        # we want columns with G>1e-9 (reduced cost negative => improve minimization): rc = -G
        idx=np.where((G[1:-1]>G[:-2])&(G[1:-1]>=G[2:])&(G[1:-1]>1e-9))[0]+1
        if verbose and it%10==0: print(f"q={q} it={it} cols={K} phase1obj={obj:.3e} maxG={G.max():.3e} t={time.time()-t0:.0f}s",flush=True)
        if obj<1e-11:
            return True,res,np.array(cols),(D,tgt,reps)
        if len(idx)==0:
            return False,res,np.array(cols),(D,tgt,reps)
        top=idx[np.argsort(-G[idx])][:max(20,R//4)]
        cols.extend(grid[top])
    return None,res,np.array(cols),(D,tgt,reps)
if __name__=="__main__":
    q=int(sys.argv[1]); T=float(sys.argv[2])
    h=float(sys.argv[3]) if len(sys.argv)>3 else 0.02
    ok,res,cols,(D,tgt,reps)=colgen(q,T=T,h=h)
    print("RESULT q=%d T=%g feasible=%s obj=%.3e"%(q,T,ok,res.fun))
    if ok:
        K=len(cols); w=res.x[:K]; sup=np.where(w>1e-12)[0]
        print("support size",len(sup),"rows+1 =",len(D)+1,"min support weight",w[sup].min())
        np.save(f"sol_q{q}.npy",np.column_stack([cols[sup],w[sup]]))
