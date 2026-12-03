"""exp15b — (antes `chk` en el scratchpad) Muestra que las "soluciones" de la relajación por grilla violan D >= 0 entre
puntos de la grilla: imprime el mínimo relativo de D en una grilla fina (n = 5 con r=1,e=1; n = 4 con r=1,e=1; n = 6 con r=2,e=0)."""
import numpy as np
from scipy.optimize import linprog
def sl(p,t,k): return np.maximum(p[None,:]-t[:,None],0)**k
for n,att in [(5,1),(4,1),(6,0)]:
  d=n-1; N=24; S=4; xs=np.arange(N+1)/S; rng=np.random.default_rng(1); tg=np.arange(-4*N,N+1)/S; tf=np.linspace(-2,N/S,200001)
  mins=[]
  for it in range(15):
    T0=int(rng.integers(3,N//2)); idx=[0]+([T0] if att else [1])+list(range(T0+1,N+1))
    w=np.zeros(N+1); w[idx]=rng.dirichlet(np.ones(len(idx))*0.5); w[0]=max(w[0],.05); w/=w.sum()
    t0=np.array([T0/S]); A_eq=np.vstack([xs**k for k in range(d)]+[sl(xs,t0,d)]); b_eq=A_eq@w
    A_ub=np.vstack([-sl(xs,tg,d),-(xs**d)[None,:]]); b_ub=np.concatenate([-(sl(xs,tg,d)@w),[-(w@xs**d)-1e-4]])
    r=linprog(rng.normal(size=N+1),A_ub=A_ub,b_ub=b_ub+1e-12,A_eq=A_eq,b_eq=b_eq,bounds=(0,None),method="highs")
    if r.status==0:
      D=sl(xs,tf,d)@(r.x-w); mins.append(D.min()/ (np.abs(D).max()))
  print(n,att,"min D relativo en grilla fina:",np.round(sorted(mins)[:5],6))
