"""exp15 — Chequeo exacto (fracciones) de la identidad de redondeo (Lema 9) para el núcleo B=(2,2,2,1), A=(4,1,1,1)."""
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
import random
from diad import colas_ge
UMAX = 2 ** 13
cache = {}
def f(ws, t):
    ws = tuple(sorted(ws))
    if len(ws) == 0: return F(1) if t <= 0 else F(0)
    if t <= 0: return F(1)
    if ws not in cache: cache[ws] = colas_ge(tuple(F(w, 8) for w in ws), UMAX // 8 + 2, 8)
    A, E = cache[ws]; return F(A[t], 2 ** E)
@lru_cache(None)
def q(k, t):
    if k == 0: return F(1) if t == 0 else F(0)
    if t <= 0: return F(0)
    s = F(0); g = 0
    while 2 ** g <= t: s += F(1, 2 ** (g + 1)) * q(k - 1, t - 2 ** g); g += 1
    return s
def trunc_tail(R, m, y):
    # P(todos T_i <= 2^m y suma >= y), T_i = 2^j con P = w 2^-j, j >= 1+log2 w
    dist = [{0: F(1)}]
    tot = {0: F(1)}
    for w in R:
        nuevo = {}
        j = (2 * w).bit_length() - 1
        while j <= m:
            pj = F(w, 2 ** j)
            for s, ps in tot.items(): nuevo[s + 2 ** j] = nuevo.get(s + 2 ** j, 0) + ps * pj
            j += 1
        tot = nuevo
    return sum(p for s, p in tot.items() if s >= y)
MIX = [(1, (2, 2, 2, 1)), (-1, (4, 1, 1, 1))]
def G(u): return sum(b * f(M, u) for b, M in MIX)
def Gk(k, t): return sum(b * sum((lambda T: __import__('math').prod(T))(T) * f(tuple(x for i, x in enumerate(M) if i not in idx), t)
                                 for idx in combinations(range(len(M)), k) for T in [tuple(M[i] for i in idx)]) for b, M in MIX)
random.seed(0); peor = 0
for _ in range(40):
    m = random.randint(3, 7); L = random.randint(3, 5)
    v = random.randint(2 ** (L - 1), 2 ** L - 1); u0 = random.randint(1, 2 ** (m + 1) - 1)
    u = v * 2 ** (m + 1) + u0
    eps = F(1, 2 ** (m + 1))
    rhs = G((v + 1) * 2 ** (m + 1))
    for k in range(1, 5):
        rhs += q(k, v) * (2 * eps) ** k * (Gk(k, u0) - Gk(k, 2 ** (m + 1)))
        F1 = F(0)
        for b, M in MIX:
            for idx in combinations(range(len(M)), k):
                pa = F(1)
                for i in idx: pa *= 2 * M[i] * eps
                R = tuple(x for i, x in enumerate(M) if i not in idx)
                F1 += b * pa * trunc_tail(R, m, 2 ** (m + 1) + u0)
        rhs += q(k, v - 1) * F1
    diff = G(u) - rhs
    peor = max(peor, abs(diff))
    assert diff == 0, (u, m, v, u0, float(diff))
print("Lema 9: identidad exacta verificada en 40 casos al azar (diferencia exacta 0).")
