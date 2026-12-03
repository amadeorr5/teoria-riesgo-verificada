"""Exp06 (R26): con nucleos f log-concavos, log-convexos o libres genericos (racionales exactos),
E_{Q_j}[M_t] NO es monotona en j en general: la propiedad usa la forma de las colas de Poisson."""
from fractions import Fraction as F
import random
random.seed(3)
def test(f,J):
    # f[s] para s=1..J ; w_0=1, w_j = sum_s f[s] w_{j-s}
    w=[F(1)]
    for j in range(1,J+1): w.append(sum(f[s]*w[j-s] for s in range(1,j+1)))
    ww=[sum(w[i]*w[m-i] for i in range(m+1)) for m in range(J+1)]
    malos=[]
    for t in range(1,J+1):
        m=[sum(f[s]*ww[j-s] for s in range(t,j+1))/w[j] for j in range(1,J+1)]
        for j in range(len(m)-1):
            if m[j+1]<m[j]: malos.append((t,j+1)); 
    return malos
J=14
res={'logconc':0,'logconv':0,'libre':0}; cnt={'logconc':0,'logconv':0,'libre':0}
for it in range(300):
    tipo=['logconc','logconv','libre'][it%3]
    if tipo=='logconc':
        inc=sorted([random.randint(-30,30) for _ in range(J)],reverse=True)  # pendientes decrecientes
    elif tipo=='logconv':
        inc=sorted([random.randint(-30,30) for _ in range(J)])
    else:
        inc=[random.randint(-30,30) for _ in range(J)]
    lf=[0]; 
    for x in inc: lf.append(lf[-1]+x)
    f=[None]+[F(2)**(v//10)*F(3)**(v%10) if False else F(11,10)**v for v in lf[:J]]
    cnt[tipo]+=1
    if test(f,J): res[tipo]+=1
print('casos con alguna violacion:',res,'de',cnt)
from collections import Counter
random.seed(5); C=Counter(); ex=None
for it in range(60):
    inc=sorted([random.randint(-30,30) for _ in range(J)],reverse=True)
    lf=[0]
    for x in inc: lf.append(lf[-1]+x)
    f=[None]+[F(11,10)**v for v in lf[:J]]
    m=test(f,J)
    for t,j in m: C[t]+=1
    if m and ex is None: ex=(inc,m[:6])
print('t que fallan:',sorted(C.items())[:10]); print(ex)
# Prueba: f(s) = P(N>=s), Poisson, contra f(s)=P(X>=s) binomial y binomial negativa
