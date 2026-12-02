"""Experimento 30: conjetura H para soportes {0..L} con L <= 3 y marginales ARBITRARIAS:
factible <=> para todo I = (I_1..I_n), I_i subconjunto de niveles {1..L_i}, m(I) <= sum_i sum_{t in I_i} P(X_i>=t) <= M(I)."""
import itertools, random
import exp22_mezcla_discreta as E
rng = random.Random(5)
def chequeoH(ms, c):
    Ls = [len(m) - 1 for m in ms]
    pats = [x for x in itertools.product(*[range(L + 1) for L in Ls]) if sum(x) in (c, c + 1)]
    if not pats: return False
    tau = [[sum(m[t:]) for t in range(1, len(m))] for m in ms]
    subs = [[S for r in range(L + 1) for S in itertools.combinations(range(1, L + 1), r)] for L in Ls]
    for I in itertools.product(*subs):
        vals = [sum(sum(1 for t in I[i] if t <= xi) for i, xi in enumerate(x)) for x in pats]
        e = sum(sum(tau[i][t - 1] for t in I[i]) for i in range(len(ms)))
        if e < min(vals) - 1e-9 or e > max(vals) + 1e-9: return False
    return True
tab = {}; malo = None
for it in range(300):
    n = rng.choice([2, 3]); ms = []
    for _ in range(n):
        w = [rng.randint(0, 30) for _ in range(rng.randint(1, 3) + 1)]; w[-1] = max(w[-1], 1); w[0] = max(w[0], 0); ms.append([x / sum(w) for x in w])
    mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
    k = (E.alcanzable(ms, c), chequeoH(ms, c)); tab[k] = tab.get(k, 0) + 1
    if k[0] != k[1] and malo is None: malo = ([[round(v, 4) for v in m] for m in ms], c)
print("arbitrarias (alcanzable, H):", tab, malo)
