"""Experimento 58 (intento 39): Afirmación Z. pmf decrecientes en {0..L}, mu <= c+1.
Con c >= max L_i - 1. Si existe un acoplamiento con S >= c c.s., ¿existe uno con S en {c, c+1}?
(Con L = 3, c = 2 cierra K3 junto con el caso S_min = 1, demostrado en el intento 38.)
Se buscan casos de borde: se fuerza que S >= c sea apenas factible, mezclando con leyes extremas."""
import itertools, random, sys
import numpy as np
from scipy.optimize import linprog
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 58)
def factible(ms, ok):
    n = len(ms); L = [len(m) for m in ms]
    P = [p for p in itertools.product(*[range(l) for l in L]) if ok(sum(p))]
    if not P: return False
    A = []; b = []
    for i in range(n):
        for v in range(L[i]):
            A.append([1.0 if p[i] == v else 0.0 for p in P]); b.append(ms[i][v])
    r = linprog(np.zeros(len(P)), A_eq=np.array(A), b_eq=np.array(b), bounds=(0, None), method="highs")
    return r.status == 0
def dec(L):
    t = rng.random()
    if t < .4: w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True)
    elif t < .6: w = [1] * (L + 1)
    elif t < .75: a = rng.randint(2, 10); w = [a] + [1] * L
    elif t < .9: k = rng.randint(1, L); w = [1] * (k + 1) + [0] * (L - k)
    else: w = sorted([rng.randint(0, 4) for _ in range(L + 1)], reverse=True); w[0] += 1
    return [x / sum(w) for x in w]
if __name__ == "__main__":
    Lmax = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    tab = {}; malos = []
    for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 300):
        n = rng.randint(2, 5 if Lmax <= 3 else 4); ms = [dec(rng.randint(1, Lmax)) for _ in range(n)]
        mu = sum(j * v for m in ms for j, v in enumerate(m))
        Lm = max(len(m) - 1 for m in ms); c = max(int(mu) if rng.random() < .5 else int(mu) - 1, Lm - 1, 1)
        if mu > c + 1: continue
        if not factible(ms, lambda s: s >= c): continue
        r = factible(ms, lambda s: c <= s <= c + 1)
        tab[r] = tab.get(r, 0) + 1
        if not r and len(malos) < 4: malos.append((c, [[round(v, 3) for v in m] for m in ms]))
    print("Z:", tab, malos)
