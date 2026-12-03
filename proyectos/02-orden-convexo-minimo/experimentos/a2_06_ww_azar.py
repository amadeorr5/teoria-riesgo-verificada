# Proyecto 02, a2_bases.md: chequeo al azar de la conjetura WW-disc para pmf no crecientes generales.
# Uso: python a2_06_ww_azar.py LMAX G n SEMILLA CANTIDAD (pesos mu_k en grilla 1/G, hasta 3 escalones).
# WW 3.2 discreta, pmf no crecientes generales: p = sum_k mu_k U_k (mu en una grilla 1/G).
# n = 3 (o 4). Condición: max L <= M <= sum L - max L, M = suma de medias entera. Exacto por LP flotante + chequeo.
import sys, itertools, random, numpy as np
from fractions import Fraction as Fr
from scipy import optimize
random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 1)
Lmax=int(sys.argv[1]); G=int(sys.argv[2]); n=int(sys.argv[3])
def rand_pmf():
    L=random.randint(1,Lmax)
    mu=[0]*(L+1)
    ks=random.sample(range(L+1),random.randint(1,min(3,L+1)))
    if L not in ks: ks[0]=L
    w=[random.randint(1,G) for _ in ks]; s=sum(w)
    for k,x in zip(ks,w): mu[k]+=Fr(x,s)
    p=[sum(mu[k]/(k+1) for k in range(v,L+1)) for v in range(L+1)]
    m2=sum(mu[k]*k for k in range(L+1))   # 2*media
    return L,p,m2
def jm(ps,M):
    Ls=[len(p)-1 for p in ps]
    rng=[range(L+1) for L in Ls[:-1]]
    pts=[t+(M-sum(t),) for t in itertools.product(*rng) if 0<=M-sum(t)<=Ls[-1]]
    if not pts: return False
    rows=[];rhs=[]
    for i,p in enumerate(ps):
        for v in range(len(p)):
            rows.append([1.0 if q[i]==v else 0 for q in pts]); rhs.append(float(p[v]))
    r=optimize.linprog(np.zeros(len(pts)),A_eq=np.array(rows),b_eq=np.array(rhs),bounds=(0,None),method='highs')
    return r.status==0
cnt={}; malos=[]; intentos=0
while sum(cnt.values())<int(sys.argv[5]) if len(sys.argv)>5 else 400:
    intentos+=1
    fam=[rand_pmf() for _ in range(n)]
    m2=sum(f[2] for f in fam)
    if m2.denominator!=1 or int(m2)%2: continue
    M=int(m2)//2; Ls=[f[0] for f in fam]
    cond=max(Ls)<=M<=sum(Ls)-max(Ls)
    ok=jm([f[1] for f in fam],M)
    cnt[(cond,ok)]=cnt.get((cond,ok),0)+1
    if cond!=ok and len(malos)<5: malos.append([(f[0],[str(x) for x in f[1]]) for f in fam]+[M])
print('n=%d Lmax=%d G=%d:'%(n,Lmax,G),cnt,'intentos',intentos); 
for m in malos: print(m)
