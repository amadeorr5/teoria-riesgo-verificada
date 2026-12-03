"""exp16 — Chequeo propio (no importa revision_2.py) de los dos puntos de revision_2.md (2026-12-03).

(a) Lema 9: la forma literal falla para la mezcla (2,2,1,1,1,1) - (4,1,1,1,1) en m=3, v=11, u0=4
    (la revisión reporta diferencia -15/2097152); la forma corregida (suma sobre c >= 1 con ventana
    c 2^{m+1}+u0 <= S_R < (c+1) 2^{m+1}) da diferencia 0. También se repite en una grilla de casos.
(b) Versión fuerte del Teorema 6: theta = (1/2, 1/8, (1/16)^6), phi = (1/4)^4.
    Delta e2 > 0, Delta e3 < 0, y D = P(S_phi >= u) - P(S_theta >= u) < 0 exacto en
    u = 976 * 2^{m+1} (unidades 1/16), m = 3, 4, 5; además g(977) = 0 y D/eps^3 -> 8 Delta e3 h3.
Todo en aritmética exacta (enteros y Fraction).
"""
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
from math import prod
import numpy as np

# ---------- colas exactas de S = sum w_i X_i, w_i enteros, X San Petersburgo (P(X=2^j)=2^-j, j>=1)
def cola_ge(ws, u):
    """P(sum w_i X_i >= u), exacto."""
    if u <= 0:
        return F(1)
    if not ws:
        return F(0)
    J = u.bit_length() + 2
    c = np.zeros(u, dtype=object); c[0] = 1
    for w in ws:
        nueva = np.zeros(u, dtype=object)
        j = 1
        while w * 2 ** j < u:
            sh = w * 2 ** j
            nueva[sh:] += c[:u - sh] * (1 << (J - j))
            j += 1
        c = nueva
    menor = int(sum(c))
    return 1 - F(menor, 1 << (J * len(ws)))

@lru_cache(None)
def q(k, t):
    if k == 0:
        return F(1) if t == 0 else F(0)
    if t <= 0:
        return F(0)
    s, g = F(0), 0
    while 2 ** g <= t:
        s += F(1, 2 ** (g + 1)) * q(k - 1, t - 2 ** g); g += 1
    return s

def ventana(R, m, lo, hi):
    """P(todos los w X <= 2^m, lo <= S_R < hi)."""
    dist = {0: F(1)}
    for w in R:
        nuevo = {}
        j = 1
        while w * 2 ** j <= 2 ** m:
            for s, p in dist.items():
                nuevo[s + w * 2 ** j] = nuevo.get(s + w * 2 ** j, F(0)) + p * F(1, 2 ** j)
            j += 1
        dist = nuevo
    return sum((p for s, p in dist.items() if lo <= s < hi), F(0))

def sub(M, idx):
    return tuple(x for i, x in enumerate(M) if i not in idx)

def lema9(MIX, m, v, u0, corregido):
    B = 2 ** (m + 1); eps = F(1, B)
    G = lambda u: sum(b * cola_ge(M, u) for b, M in MIX)
    lhs = G(v * B + u0)
    rhs = G((v + 1) * B)
    n = max(len(M) for _, M in MIX)
    for k in range(1, n + 1):
        Gk = lambda t: sum(b * sum(prod(M[i] for i in idx) * cola_ge(sub(M, idx), t)
                                   for idx in combinations(range(len(M)), k)) for b, M in MIX)
        rhs += q(k, v) * (2 * eps) ** k * (Gk(u0) - Gk(B))
        cs = range(1, n + 1) if corregido else [1]
        for c in cs:
            Fkc = F(0)
            for b, M in MIX:
                for idx in combinations(range(len(M)), k):
                    pa = prod((2 * M[i] * eps for i in idx), start=F(1))
                    R = sub(M, idx)
                    hi = (c + 1) * B if corregido else 10 ** 9
                    Fkc += b * pa * ventana(R, m, c * B + u0, hi)
            rhs += q(k, v - c) * Fkc
    return lhs - rhs

print("(a) Lema 9")
MIX5 = [(1, (2, 2, 1, 1, 1, 1)), (-1, (4, 1, 1, 1, 1))]
d_lit = lema9(MIX5, 3, 11, 4, False)
d_cor = lema9(MIX5, 3, 11, 4, True)
print("  mezcla (2,2,1,1,1,1)-(4,1,1,1,1), m=3, v=11, u0=4: literal", d_lit, " corregida", d_cor)
assert d_lit == F(-15, 2097152) and d_cor == 0
MIX4 = [(1, (2, 2, 2, 1)), (-1, (4, 1, 1, 1))]
nlit = ncor = n4 = tot = 0
for m in (3, 4):
    for v in (9, 11, 13):
        for u0 in (1, 4, 7, 2 ** (m + 1) - 1):
            tot += 1
            nlit += lema9(MIX5, m, v, u0, False) != 0
            ncor += lema9(MIX5, m, v, u0, True) != 0
            n4 += lema9(MIX4, m, v, u0, False) != 0
print("  grilla de %d casos: literal != 0 en %d (|M|=5,6); corregida != 0 en %d; nucleo |M|=4 literal != 0 en %d"
      % (tot, nlit, ncor, n4))
assert ncor == 0 and n4 == 0 and nlit > 0

print("(b) Teorema 6, version fuerte")
th = [F(1, 2), F(1, 8)] + [F(1, 16)] * 6
ph = [F(1, 4)] * 4
e = lambda t, k: sum((prod(c) for c in combinations(t, k)), F(0))
de2, de3 = e(ph, 2) - e(th, 2), e(ph, 3) - e(th, 3)
print("  Delta e2 =", de2, " Delta e3 =", de3)
assert de2 == F(5, 256) and de3 == F(-5, 2048)
# mayorización: revision_2.md dice theta > phi; se chequea en las dos direcciones
cs = lambda t: [sum(sorted(t + [F(0)] * (8 - len(t)), reverse=True)[:i]) for i in range(1, 9)]
may_tp = all(a >= b for a, b in zip(cs(th), cs(ph)))
may_pt = all(a >= b for a, b in zip(cs(ph), cs(th)))
print("  sumas parciales theta:", [str(x) for x in cs(th)])
print("  sumas parciales phi:  ", [str(x) for x in cs(ph)])
print("  theta mayoriza a phi:", may_tp, "  phi mayoriza a theta:", may_pt, "(incomparables)")
assert not may_tp and not may_pt
Q = lambda k, t: 1 - sum(q(k, s) for s in range(t))
t = 977; L = 10; p = F(1, 2 ** L)
g = Q(2, t) - 2 * Q(1, t); h3 = 3 * Q(1, t) - 3 * Q(2, t) + Q(3, t)
print("  t=977: fase", float(F(t, 512)), " g(t) =", g, " h3/p^3 =", h3 / p ** 3)
assert g == 0 and h3 / p ** 3 >= 8
wth = [int(16 * x) for x in th]; wph = [int(16 * x) for x in ph]
for m in (3, 4, 5):
    # u en unidades 1/16 (pesos enteros w = 16 theta): el epsilon de la Prop. 7 es 16 / 2^{m+1}
    eps = F(16, 2 ** (m + 1)); u = 976 * 2 ** (m + 1)
    D = cola_ge(wph, u) - cola_ge(wth, u)
    print("  m=%d u=%d (1/16): D = %.6e  D/eps^3 = %.6e  pred 8*De3*h3 = %.6e  D<0: %s"
          % (m, u, float(D), float(D / eps ** 3), float(8 * de3 * h3), D < 0))
    assert D < 0
print("TODO OK")
