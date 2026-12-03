"""exp15 — (antes `toque2` en el scratchpad) Búsqueda de toques con r = 1, e = 0 imponiendo D >= 0 SÓLO en una grilla de t
(paso 1/S): es una RELAJACIÓN. Si el LP es infactible, la configuración no existe en esa grilla de Y; si es factible,
puede ser un artefacto (ver exp15b). Uso: python exp15_toque_grilla.py n N S TR"""
import numpy as np, sys
from math import comb
from scipy.optimize import linprog
# n impar; Y en grilla fina {0..N}/S; X: átomo en 0 y masa en {T0+1..N}/S (múltiplos de S); D(t0)=0, t0=T0/S
n=int(sys.argv[1]); N=int(sys.argv[2]); S=int(sys.argv[3]); TR=int(sys.argv[4]); d=n-1
xs=np.arange(N+1)/S
def sl(p,t,k): return np.maximum(p[None,:]-t[:,None],0)**k
rng=np.random.default_rng(0)
tg=np.arange(-4*N,N+1)/S
tot=ok=0
for it in range(TR):
  T0=rng.integers(1,N//2)
  w=np.zeros(N+1); idx=[0]+list(range(T0+1,N+1))
  w[idx]=rng.dirichlet(np.ones(len(idx))*0.5); w[0]=max(w[0],0.05); w/=w.sum()
  t0=np.array([T0/S])
  A_eq=np.vstack([xs**k for k in range(d)]+[sl(xs,t0,d)]); b_eq=A_eq@w
  A_ub=np.vstack([-sl(xs,tg,d), -(xs**d)[None,:]]); b_ub=np.concatenate([-(sl(xs,tg,d)@w),[-(w@xs**d)-1e-4]])
  r=linprog(rng.normal(size=N+1),A_ub=A_ub,b_ub=b_ub+1e-12,A_eq=A_eq,b_eq=b_eq,bounds=(0,None),method="highs")
  tot+=1; ok+= r.status==0
  if r.status==0 and ok<=2: print("Y factible: t0=",T0/S, np.round(w,3), np.round(r.x,3))
print("n=%d intentos=%d Y factibles=%d"%(n,tot,ok))
