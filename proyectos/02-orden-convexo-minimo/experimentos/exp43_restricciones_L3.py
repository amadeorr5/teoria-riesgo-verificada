"""Experimento 43 (intento 22): L = 3, pmf decrecientes, casos donde S in {c,c+1} es alcanzable.
¿Qué conteos por nivel se pueden exigir de dos valores sin perder factibilidad?
N_t = #{X_i >= t}, M_t = #{X_i = t}. Se prueba exigir (además de S in {c,c+1}):
 R3: N_3 = M_3 in {floor, ceil} de su media;  R2: M_2 dos valores;  R23: ambos;  RN2: N_2 dos valores;
 RN: N_1, N_2, N_3 todos de dos valores."""
import itertools, random, sys, math
import numpy as np
from scipy import optimize
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 43)
def dec(L):
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); return [x / sum(w) for x in w]
def fact(ms, filtro):
    pts = [x for x in itertools.product(*[range(len(m)) for m in ms]) if filtro(x)]
    if not pts: return False
    A = [[1.0 if x[i] == v else 0 for x in pts] for i, m in enumerate(ms) for v in range(len(m))]
    b = [v for m in ms for v in m]
    return optimize.linprog(np.zeros(len(pts)), A_eq=A, b_eq=b, bounds=(0, None), method="highs").status == 0
def dosv(cnt, media): return cnt in (math.floor(media), math.floor(media) + 1)
if __name__ == "__main__":
    tab = {}
    for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 120):
        n = rng.randint(2, 5); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
        mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
        base = lambda x: sum(x) in (c, c + 1)
        if not fact(ms, base): continue
        EM = {t: sum(m[t] for m in ms if len(m) > t) for t in (1, 2, 3)}
        EN = {t: sum(sum(m[t:]) for m in ms if len(m) > t) for t in (1, 2, 3)}
        M = lambda x, t: sum(v == t for v in x); N = lambda x, t: sum(v >= t for v in x)
        r = (fact(ms, lambda x: base(x) and dosv(M(x, 3), EM[3])),
             fact(ms, lambda x: base(x) and dosv(M(x, 2), EM[2])),
             fact(ms, lambda x: base(x) and dosv(M(x, 3), EM[3]) and dosv(M(x, 2), EM[2])),
             fact(ms, lambda x: base(x) and dosv(N(x, 2), EN[2])),
             fact(ms, lambda x: base(x) and all(dosv(N(x, t), EN[t]) for t in (1, 2, 3))))
        tab[r] = tab.get(r, 0) + 1
    print("(R3, R2, R23, RN2, RN):", tab)
