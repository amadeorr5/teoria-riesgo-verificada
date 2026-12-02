"""Experimento 27 (intento 6): lema de fusión. Si f es decreciente en {0..a} y g en {0..b}, ¿existe un
acoplamiento con X+Y decreciente en {0..a+b}? (Restricciones lineales: LP de factibilidad.)
También: ¿y con soporte acotado por K < a+b?"""
import itertools, random, sys
import numpy as np
from scipy import optimize
rng = random.Random(3)
def fusion(f, g, K=None):
    a, b = len(f) - 1, len(g) - 1; K = a + b if K is None else K
    pares = [(x, y) for x in range(a + 1) for y in range(b + 1) if x + y <= K]
    nv = len(pares)
    A_eq = [[1.0 if p[0] == v else 0 for p in pares] for v in range(a + 1)] + [[1.0 if p[1] == v else 0 for p in pares] for v in range(b + 1)]
    b_eq = list(f) + list(g)
    A_ub = []; b_ub = []
    for s in range(K):   # P(S=s+1) - P(S=s) <= 0
        A_ub.append([(1.0 if sum(p) == s + 1 else 0) - (1.0 if sum(p) == s else 0) for p in pares]); b_ub.append(0)
    r = optimize.linprog(np.zeros(nv), A_ub=(A_ub or None), b_ub=(b_ub or None), A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    return r.status == 0
def dec(L):
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); return [x / sum(w) for x in w]
ok = sum(fusion(dec(rng.randint(0, 5)), dec(rng.randint(0, 5))) for _ in range(300)); print("fusión decreciente en {0..a+b}:", ok, "/ 300")
u = all(fusion([1/(a+1)]*(a+1), [1/(b+1)]*(b+1)) for a in range(7) for b in range(7)); print("uniformes U{0..a}+U{0..b} -> decreciente:", u)
