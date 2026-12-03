"""exp07 — Certificado global (en todo R) y exacto para el contraejemplo n = 4.

Psi(z) = l0 + l1 z + l2 z^2 + l3 z^3 + m1 (z-5/2)_+^2 + m2 (z-3)_+^2 - k1 (t1-z)_+^3 - k2 (z-5)_+^3,  t1 = 51/50.
Desigualdades válidas para todo Z con X <=_{3-cx} Z <=_{4-cx} Y (ver TEOREMA.md):
  E Z^k = E Y^k (k=1,2,3);  E(Z-t)_+^2 >= E(X-t)_+^2 (t = 5/2, 3);  E(Z-5)_+^3 <= E(Y-5)_+^3 = 0;
  E(t1-Z)_+^3 <= E(t1-Y)_+^3   [pues (t1-z)_+^3 = (z-t1)_+^3 - (z-t1)^3 y los momentos de orden <= 3 coinciden].
Entonces E Psi(Z) >= val := sum l_k E Y^k + m1 E(X-5/2)_+^2 + m2 E(X-3)_+^2 - k1 E(t1-Y)_+^3 > 0,
pero Psi <= 0 en todo R: contradicción. Chequeo exacto en racionales:
  [t1, 5]: Bernstein con subdivisión;  z <= t1 y z >= 5: coeficientes del polinomio en s >= 0 (todos <= 0) o Bernstein.
"""
from fractions import Fraction as F
from math import comb
import json
X = [F(3,50), F(0), F(11,20), F(1,100), F(19,50), F(0)]
Y = [F(0), F(111,400), F(0), F(119,200), F(1,20), F(31,400)]
l1, l2, l3 = F(-9379,5000), F(10753,10000), F(-1947,10000)
m1, m2 = F(3069,5000), F(1931,5000)
t1, k1, k2 = F(51,50), F(300), F(1)
l0 = F(99,100)
E = lambda P, f: sum(P[i] * f(F(i)) for i in range(6))
pos = lambda v: v if v > 0 else F(0)
l = [l0, l1, l2, l3]
val = sum(l[k] * E(Y, lambda i: i**k) for k in range(4)) + m1 * E(X, lambda i: pos(i - F(5,2))**2) \
    + m2 * E(X, lambda i: pos(i - 3)**2) - k1 * E(Y, lambda i: pos(t1 - i)**3) - k2 * E(Y, lambda i: pos(i - 5)**3)
print("val =", val, "=", float(val), "> 0:", val > 0)
def coefs(a, h, terms):
    out = [F(0)] * 4
    for c, t0, k, sgn in terms:   # c * (sgn*(z - t0))^k, z = a + h u
        A = sgn * (a - t0); H = sgn * h
        for i in range(k + 1): out[i] += c * comb(k, i) * A ** (k - i) * H ** i
    return out
def terms_on(a, b):  # términos activos en [a,b] (sin nodos interiores)
    T = [(l[k], F(0), k, 1) for k in range(4)]
    if a >= F(5,2): T.append((m1, F(5,2), 2, 1))
    if a >= 3: T.append((m2, F(3), 2, 1))
    if a >= 5: T.append((-k2, F(5), 3, 1))
    if b <= t1: T.append((-k1, t1, 3, -1))
    return T
def bern_le0(a, b, dep=0):
    c = coefs(a, b - a, terms_on(a, b))
    bern = [sum(F(comb(k, i), comb(3, i)) * c[i] for i in range(k + 1)) for k in range(4)]
    if all(x <= 0 for x in bern): return True, [(a, b)]
    if bern[0] > 0 or bern[3] > 0 or dep > 40: return False, []
    mm = (a + b) / 2
    o1, n1 = bern_le0(a, mm, dep + 1); o2, n2 = bern_le0(mm, b, dep + 1)
    return o1 and o2, n1 + n2
knots = [F(0), t1, F(5,2), F(3), F(5)]
todo = True; subs = []
for a, b in zip(knots, knots[1:]):
    o, s = bern_le0(a, b); todo &= o; subs += s
print("Psi <= 0 en [0,5]:", todo, " subintervalos:", len(subs), [str(a) + "-" + str(b) for a, b in subs])
cl = coefs(F(0), F(-1), terms_on(F(-1), F(0)))   # z = -s
print("z <= 0 (z = -s): coef en s:", [str(x) for x in cl], " todos <= 0:", all(x <= 0 for x in cl))
cr = coefs(F(5), F(1), terms_on(F(5), F(6)))    # z = 5 + s
print("z >= 5 (z = 5+s): coef en s:", [str(x) for x in cr], " todos <= 0:", all(x <= 0 for x in cr))
json.dump({"X": [str(v) for v in X], "Y": [str(v) for v in Y], "l": [str(v) for v in l], "m1": str(m1), "m2": str(m2),
           "t1": str(t1), "k1": str(k1), "k2": str(k2), "val": str(val), "subintervalos": [[str(a), str(b)] for a, b in subs]},
          open("exp07_certificado.json", "w"), indent=1)
