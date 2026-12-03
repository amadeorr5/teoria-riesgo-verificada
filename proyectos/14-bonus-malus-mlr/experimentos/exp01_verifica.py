"""Proyecto 14, exp01: verificación independiente del contraejemplo del radar (R26) y de la
recursión de cortes. Cadena: sin siniestros baja un paso (0 se queda); con n >= 1 siniestros va a
T(j, n) (n >= 3 usa la tercera columna). N ~ Poisson(lam).
(1) estacionaria por álgebra lineal (mpmath, 60 dígitos);
(2) recursión de cortes: w_0 = 1, w_{j+1} = sum_{i<=j} w_i P(T(i,N) > j) / P(N=0)."""
import mpmath as mp
mp.mp.dps = 60
T = [(1,3,7),(2,3,7),(2,5,7),(3,5,7),(5,5,7),(5,7,7),(6,7,7),(7,7,7)]
K = 7
def probs(lam):
    p0 = mp.e**(-lam); p1 = lam*p0; p2 = lam**2/2*p0
    return [p0, p1, p2, 1-p0-p1-p2]
def estacionaria(lam):
    pr = probs(lam); P = mp.zeros(K+1, K+1)
    for j in range(K+1):
        P[j, max(j-1, 0)] += pr[0]
        for n in (1, 2, 3): P[j, T[j][n-1]] += pr[n]
    A = mp.zeros(K+2, K+1)
    for i in range(K+1):
        for j in range(K+1): A[j, i] = P[i, j] - (1 if i == j else 0)
    for i in range(K+1): A[K+1, i] = 1
    b = mp.zeros(K+2, 1); b[K+1] = 1
    x = mp.lu_solve(A.T*A, A.T*b)
    return [x[i] for i in range(K+1)]
def cortes(lam):
    pr = probs(lam); w = [mp.mpf(1)]
    for j in range(K):
        s = 0
        for i in range(j+1):
            s += w[i]*sum(pr[n] for n in (1, 2, 3) if T[i][n-1] > j)
        w.append(s/pr[0])
    t = sum(w); return [x/t for x in w]
l1, l2 = mp.mpf('0.18'), mp.mpf('0.33')
a1, a2 = estacionaria(l1), estacionaria(l2)
c1, c2 = cortes(l1), cortes(l2)
print("max |estacionaria - cortes| =", mp.nstr(max(abs(a-b) for a, b in zip(a1+a2, c1+c2)), 5))
r = [c2[j]/c1[j] for j in range(K+1)]
print("cociente pi_l2/pi_l1 por clase:", [mp.nstr(x, 6) for x in r])
print("decrece entre las clases 5 y 6:", r[6] < r[5])
