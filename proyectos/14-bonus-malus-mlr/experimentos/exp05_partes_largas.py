"""Exp05 (R26, h = 1, 03/12/2026): con f(s) = c_{s-1}(lam) (colas de Poisson), chequea a 60 digitos que
E_{Q_j}[M_t] = sum_{s>=t} f(s)(w*w)_{j-s}/w_j es no decreciente en j para todo t (j <= 45), y que el
score s_j = d/dlam log w_j es no decreciente. Ver REDUCCION_h1.md."""
import mpmath as mp
mp.mp.dps=60
J=45
peor=[]
for lam in [0.001,0.01,0.05,0.1,0.3,0.5,1,1.5,2,3,5,8,12,20]:
    lam=mp.mpf(lam); mu=mp.e**lam
    c=[]; term=mp.mpf(1); tail=mu-1   # c_d = sum_{k>=d+1}; compute tails directly
    terms=[lam**k/mp.factorial(k) for k in range(J+200)]
    c=[mp.fsum(terms[d+1:]) for d in range(J+1)]
    cc=lambda d: mu if d==-1 else c[d]
    w=[mp.mpf(1)]
    for j in range(J): w.append(mp.fsum(c[d]*w[j-d] for d in range(j+1)))
    ww=[mp.fsum(w[i]*w[m-i] for i in range(m+1)) for m in range(J+1)]
    malo=0; minimo=mp.inf
    for t in range(1,J):
        m=[mp.fsum(cc(s-1)*ww[j-s] for s in range(t,j+1))/w[j] for j in range(1,J+1)]
        for j in range(len(m)-1):
            dif=m[j+1]-m[j]
            if dif< -mp.mpf(10)**-40: malo+=1
    # tambien score directo
    sc=[mp.fsum(cc(s-2)*ww[j-s] for s in range(1,j+1))/w[j] for j in range(1,J+1)]
    malsc=sum(1 for j in range(len(sc)-1) if sc[j+1]<sc[j])
    print(float(lam),'violaciones E[M_t] creciente:',malo,' score no creciente:',malsc)
