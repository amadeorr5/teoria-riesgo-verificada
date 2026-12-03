"""Intento 61: φ_k(p) = min E(S-k)_+ comparado con la cota por particiones: bloques de 1 (E(X_i-k)_+), de 2
(contramonótono, exacto para n=2) y de >=3 (μ_B - k), usando (a+b-k)_+ >= (a-k)_+ + (b-k)_+.
Uso: exp89_cotas_phi.py L [K|todo|gen]  (K: T>1, mu<L; todo: no crecientes sin filtro; gen: pmf cualesquiera)"""
import random, sys
from lp_comun import mk_todos
from exp85_L4_lp import pmf_dec, media, T
def particiones(s):
    if not s: yield []; return
    a=s[0]
    for p in particiones(s[1:]):
        yield [[a]]+p
        for i in range(len(p)): yield p[:i]+[[a]+p[i]]+p[i+1:]
def ESk(m,k): return sum(max(v-k,0)*p for v,p in enumerate(m))
def contra(m1,m2,k):
    # E(X+Y-k)_+ con acoplamiento contramonótono (óptimo para n=2)
    import numpy as np
    F1=np.cumsum([float(x) for x in m1]); F2=np.cumsum([float(x) for x in m2])
    cortes=sorted(set([0.0,1.0]+[min(max(x,0.0),1.0) for x in F1]+[min(max(1-x,0.0),1.0) for x in F2]))
    tot=0.0
    for a,b in zip(cortes,cortes[1:]):
        u=(a+b)/2
        x=int(np.searchsorted(F1,u,side='left')); y=int(np.searchsorted(F2,1-u,side='left'))
        tot+=(b-a)*max(x+y-k,0)
    return tot
def psi(margs,k):
    best=0
    for P in particiones(list(range(len(margs)))):
        val=sum((ESk(margs[B[0]],k) if len(B)==1 else contra(margs[B[0]],margs[B[1]],k) if len(B)==2 else max(0,float(sum(media([margs[i]]) for i in B))-k)) for B in P)
        best=max(best,val)
    return best
L=int(sys.argv[1]); modo=sys.argv[2] if len(sys.argv)>2 else 'K'; rnd=random.Random(7); tot=0; ig={}; ej=[]
while tot<int(sys.argv[3] if len(sys.argv)>3 else 200):
    n=rnd.choice([3,3,4,4,5])
    if modo=='gen':   # pmf cualesquiera (no monótonas): control
        margs=[]
        for _ in range(n):
            w=[rnd.choice([0,0,0,1,2,5,13]) for _ in range(L+1)]
            if sum(w)==0: w[0]=1
            from fractions import Fraction as Fr
            margs.append([Fr(x,sum(w)) for x in w])
    else: margs=[pmf_dec(rnd,L) for _ in range(n)]
    mu=media(margs)
    if modo=='K' and not (T(margs)>1 and mu<L): continue
    tot+=1; mk=mk_todos(margs)
    for k in range(1,L):
        b=psi(margs,k); ig.setdefault(k,[0,0]); ig[k][1]+=1
        if abs(float(mk.get(k,0))-float(b))<1e-9: ig[k][0]+=1
        elif len(ej)<6: ej.append((k,n,round(mk[k],4),round(float(b),4)))
print('L=%d familias %d; phi_k = cota por particiones:'%(L,tot),ig); print(ej)
