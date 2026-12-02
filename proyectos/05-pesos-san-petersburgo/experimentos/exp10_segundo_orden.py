"""exp10 — Término de segundo orden de la cola (Teorema 6).

Predicción (TEOREMA.md, Teorema 6): para theta, phi diádicos y x = phi_f * 2^N con fase phi_f en (1,2]
(fase genérica: sin bandera), [P(S_phi >= x) - P(S_theta >= x)] * x^2 -> (e2(phi) - e2(theta)) * phi_f^2 * gamma(phi_f),
con gamma(f) = 2^{J+2} - 4, J = floor(log2(1/(f-1))), así que gamma = 0 en (3/2, 2].
(1) Se compara con el cómputo exacto para A=(1/2,1/8^4), B=(1/4^3,1/8^2) en fases genéricas.
(2) Condición necesaria e2(theta) <= e2(phi): se chequea en todos los pares de Kraft (k<=5, largo<=7) que dominan.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
import math, sys
from diad import colas_ge, domina

def e2(t): return sum(a*b for a,b in combinations(t,2))
def gamma(f):
    if f > 1.5: return 0
    J = math.floor(math.log2(1/(f-1))); return 2**(J+2)-4

A=(F(1,2),)+(F(1,8),)*4; B=(F(1,4),)*3+(F(1,8),)*2
de2 = e2(B)-e2(A)
print("e2(A) =", e2(A), " e2(B) =", e2(B), " Delta =", de2)
YM = 2**15
Ca,Ea = colas_ge(A,YM,8); Cb,Eb = colas_ge(B,YM,8)
for N in [12,14,15]:
    lo = 2**N
    out=[]
    for f in [1.0+3/64+1/1024, 1.1+1/1024, 1.2+1/1024, 1.3+1/1024, 1.45+1/1024, 1.6+1/1024, 1.7+1/1024, 1.9+1/1024]:
        u = int(lo*f)+1   # u en unidades de 1/8; x = u/8, fase = u/lo
        D = Cb[u]/2**Eb - Ca[u]/2**Ea
        x = u/8; ph = u/lo
        out.append((round(ph,4), round(D*x*x,4), round(float(de2)*ph*ph*gamma(ph),4)))
    print("N=%d (fase, D x^2 exacto, prediccion):"%(N+3), out)

def kraft(K, L):
    pesos = [F(1, 2 ** k) for k in range(K + 1)]
    return [c for n in range(1, L + 1) for c in combinations_with_replacement(pesos, n) if sum(c) == 1]
V = kraft(5,7); viol = 0; dom = 0
for t in V:
    for p in V:
        if t != p and domina(t, p, 512)[0]:
            dom += 1
            if e2(t) > e2(p): viol += 1; print("VIOLA e2:", t, p)
print("pares que dominan:", dom, " violaciones de e2(theta) <= e2(phi):", viol)
