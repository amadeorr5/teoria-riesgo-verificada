"""exp06 — Misma estructura (patas + bloque de producto constante) para marginales idénticas con densidad (1+θx)/2: raíz s* de E(s), valor V(s*) y LP n=30,40 con extrapolación C/n²."""
import numpy as np, sys
from scipy.integrate import quad
from scipy.optimize import brentq, minimize
sys.path.insert(0,'.')
import exp02_lp_continuo as e
for th in [-0.9,-0.7,-0.5,-0.3]:
    f=lambda x:(1+th*x)/2
    F=lambda x:(x+1)/2+th*(x*x-1)/4
    Q=lambda u: brentq(lambda x:F(x)-u,-1,1,xtol=1e-14) if 0<u<1 else (-1.0 if u<=0 else 1.0)
    def E(s):
        al,be=Q(s),Q(1-s/2)
        if be>=0: return np.nan
        m=1-1.5*s
        return 3*quad(lambda x:np.log(-x)*f(x),al,be)[0]/m-(2*np.log(-al)+np.log(-be))
    ss=np.linspace(0.3,0.66,73); ev=[E(s) for s in ss]
    roots=[]
    for i in range(len(ss)-1):
        if np.isfinite(ev[i]) and np.isfinite(ev[i+1]) and ev[i]*ev[i+1]<0: roots.append(brentq(E,ss[i],ss[i+1]))
    out=[]
    for s in roots:
        al,be=Q(s),Q(1-s/2);k=-al*al*be
        V=1.5*quad(lambda u:Q(u)**2*Q(1-u/2),0,s,limit=200)[0]-k*(1-1.5*s)
        out.append((round(s,5),round(V,6)))
    Mlp=[e.resolver((th,)*3,n,+1)[0] for n in (30,40)]
    ext=Mlp[1]+(Mlp[1]-Mlp[0])*(1/1600)/(1/900-1/1600)
    print("θ=%.1f raíces (s*,V):"%th,out," LP n=30,40:",[round(m,5) for m in Mlp]," extrap C/n²: %.5f"%ext, flush=True)
