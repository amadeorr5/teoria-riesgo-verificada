"""exp11 — Término de tercer orden en las fases (3/2, 2] (Proposición 7).

Predicción: si e2(theta) = e2(phi) a segundo orden no hay término (gamma = 0 en (3/2,2]), y
  [P(S_phi >= x) - P(S_theta >= x)] x^3 -> (e3(phi) - e3(theta)) * f^3 * (24 * 2^{-ceil(log2(f - 3/2))} - 40),
con f la fase de x (x = f 2^N, fase genérica, sin bandera).
Para A=(1/2,1/8^4), B=(1/4^3,1/8^2): Delta e3 = 5/256, y el ínfimo en (3/2,2] es (5/32)(7/4)^3 = 0.8374 (f -> 7/4+).
"""
from fractions import Fraction as F
from itertools import combinations
import math
from diad import colas_ge

def e(t, k):
    s = F(0)
    for c in combinations(t, k):
        p = F(1)
        for a in c: p *= a
        s += p
    return s
def h3(f): return 24 * 2 ** (-math.ceil(math.log2(f - 1.5))) - 40

A=(F(1,2),)+(F(1,8),)*4; B=(F(1,4),)*3+(F(1,8),)*2
print("Delta e_k (B-A), k=1..5:", [str(e(B,k)-e(A,k)) for k in range(1,6)])
de3 = float(e(B,3)-e(A,3))
YM = 2**15
Ca,Ea = colas_ge(A,YM,8); Cb,Eb = colas_ge(B,YM,8)
for N in [12,14,15]:
    lo = 2**N; out=[]
    for f in [1.55, 1.6, 1.65, 1.7, 1.74, 1.76, 1.8, 1.9, 1.99]:
        u = int(lo*f) + 3
        D = Cb[u]/2**Eb - Ca[u]/2**Ea; x = u/8; ph = u/lo
        out.append((round(ph,4), round(D*x**3,4), round(de3*ph**3*h3(ph),4)))
    print("N=%d (fase, D x^3 exacto, prediccion):"%(N+3), out)
print("infimo predicho en (3/2,2]:", 5/32*(7/4)**3)
