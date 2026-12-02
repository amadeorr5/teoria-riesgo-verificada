"""Experimento 50 (intento 29): pmf decrecientes con L_i <= 3, T > 1, W = sum P(X_i = 3).
 (P) mu - 2 >= W  =>  S in {c, c+1} alcanzable (c = floor mu)?
 (Q) mu - 2 <= W  =>  G_3 alcanzable: {X_i = 3} excluyentes (S = 3) y cuerpo en {1,2}?  Para (Q) se chequean
     además las condiciones del teorema c = 1 sobre el cuerpo (masas r_i - (W - w_i), p_i, q_i)."""
import random, sys, math, collections, itertools
import numpy as np
from scipy import optimize
import exp22_mezcla_discreta as E
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 50)
def dec(L):
    t = rng.random()
    if t < .6: w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True)
    elif t < .75: w = [1] * (L + 1)
    elif t < .9: a = rng.randint(2, 10); w = [a] + [1] * L
    else: w = sorted([rng.randint(1, 4) for _ in range(L + 1)], reverse=True)
    w = w + [0] * (3 - L); return [x / sum(w) for x in w]
def G3(ms):
    n = len(ms); pts = [x for x in itertools.product(range(4), repeat=n)
                        if (sum(x) == 3 and max(x) == 3) or (max(x) <= 2 and sum(x) in (1, 2))]
    A = [[1.0 if x[i] == v else 0 for x in pts] for i in range(n) for v in range(4)]
    b = [m[v] for m in ms for v in range(4)]
    return optimize.linprog(np.zeros(len(pts)), A_eq=A, b_eq=b, bounds=(0, None), method="highs").status == 0
def cond_c1(ms):
    W = sum(m[3] for m in ms); B = 1 - W
    if any(m[0] - (W - m[3]) < -1e-12 for m in ms): return False
    T = sum(m[1] + m[2] for m in ms); mub = sum(m[1] + 2 * m[2] for m in ms)
    Q = sum(m[2] for m in ms)
    return T >= B - 1e-12 and B - 1e-12 <= mub <= 2 * B + 1e-12 and all(m[1] + m[2] + Q - m[2] <= B + 1e-12 for m in ms)
cnt = collections.Counter(); malos = []
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 400):
    n = rng.randint(2, 6); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
    mu = sum(j * v for m in ms for j, v in enumerate(m)); W = sum(m[3] for m in ms)
    if sum(1 - m[0] for m in ms) <= 1 + 1e-12 or abs(mu - round(mu)) < 1e-9: continue
    if mu - 2 >= W:
        ok = E.alcanzable([m[:max(j for j in range(4) if m[j] > 0) + 1] for m in ms], math.floor(mu)); cnt[("P", n >= 3, ok)] += 1
        if not ok and len(malos) < 4: malos.append(("P", [[round(v, 3) for v in m] for m in ms]))
    else:
        g, cc = G3(ms), cond_c1(ms); cnt[("Q", n >= 3, g, cc)] += 1
        if not g and len(malos) < 4: malos.append(("Q", [[round(v, 3) for v in m] for m in ms]))
print(sorted(cnt.items(), key=str)); print(malos)
