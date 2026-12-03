# Proyecto 02, a2_bases.md: chequeo exhaustivo de la conjetura WW-disc en la clase de dos niveles.
# Uso: python a2_05_ww_discreta.py LMAX. Imprime ((n.o de mezclas, condición de medias, JM por LP), cantidad).
# Conjetura "WW 3.2 discreta" en la clase: tres pmf no crecientes, cada una uniforme o lam U_a + (1-lam) U_b.
# Condición de medias: max L <= M <= sum L - max L, con M = suma de medias entera.
import sys, itertools, numpy as np
from fractions import Fraction as Fr
from scipy import optimize
def comps(Lmax):
    out=[]
    for b in range(0,Lmax+1):
        out.append(('U',b,Fr(1),0))
        for a in range(b):
            d=b-a
            for t in range(1,d):  # media (a+t)/2, lam=(d-t)/d
                out.append(('W',b,Fr(d-t,d),a))
    return out
def pmf(c):
    k,b,lam,a=c
    if k=='U': return [1.0/(b+1)]*(b+1)
    return [ (float(lam)/(a+1) if v<=a else 0)+(1-float(lam))/(b+1) for v in range(b+1)]
def media2(c):
    k,b,lam,a=c
    return b if k=='U' else a+ (b-a)*(1-lam)  # 2*media
def jm(cs,M):
    ps=[pmf(c) for c in cs]; L=[c[1] for c in cs]
    pts=[(x,y,M-x-y) for x in range(L[0]+1) for y in range(L[1]+1) if 0<=M-x-y<=L[2]]
    if not pts: return False
    rows=[];rhs=[]
    for i in range(3):
        for v in range(L[i]+1):
            rows.append([1.0 if p[i]==v else 0 for p in pts]); rhs.append(ps[i][v])
    r=optimize.linprog(np.zeros(len(pts)),A_eq=np.array(rows),b_eq=np.array(rhs),bounds=(0,None),method='highs')
    return r.status==0
Lmax=int(sys.argv[1]); C=comps(Lmax)
res={}; ej={}
for cs in itertools.combinations_with_replacement(C,3):
    m2=sum(media2(c) for c in cs)
    if m2.denominator!=1 or int(m2)%2: continue
    M=int(m2)//2; L=[c[1] for c in cs]
    nmix=sum(c[0]=='W' for c in cs)
    cond= max(L)<=M<=sum(L)-max(L)
    ok=jm(cs,M)
    k=(nmix,cond,ok); res[k]=res.get(k,0)+1
    if cond!=ok: ej.setdefault(k,[]).append(cs)
print(sorted(res.items()))
for k,v in ej.items(): print(k,len(v),[(c[0],c[3],c[1],str(c[2])) for c in v[0]])
