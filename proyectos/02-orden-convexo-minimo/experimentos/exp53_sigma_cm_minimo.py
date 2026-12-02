"""Experimento 53 (intento 32): con pmf decrecientes (L hasta 4), ¿TODO acoplamiento Σ-contramonótono es el mínimo
convexo? Se generan acoplamientos Σ-CM por descenso de intercambios (exp52) sobre N átomos y se comparan
sus primas stop-loss con m_k (LP). Si fuera cierto, C3 sería: 'Σ-CM => mínimo' (PW 2015 prueban la recíproca)."""
import random, sys, itertools
from exp52_sigma_cm import descenso, N
import exp52_sigma_cm as X
from lp_comun import mk_todos
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 53); X.rng = rng
def dec_ent(L):
    while True:
        cuts = sorted(rng.randint(0, N) for _ in range(L))
        w = sorted([rng.randint(1, 10) for _ in range(L + 1)], reverse=True); s = sum(w)
        c = [v * N // s for v in w]; c[0] += N - sum(c)
        if all(c[j] >= c[j + 1] for j in range(L)) and c[-1] > 0: return c
tab = {}; malos = []
Lmax = int(sys.argv[3]) if len(sys.argv) > 3 else 4
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 60):
    n = rng.randint(3, 4); cnts = [dec_ent(rng.randint(1, Lmax)) for _ in range(n)]
    cols = []
    for c in cnts:
        col = [j for j, v in enumerate(c) for _ in range(v)]; rng.shuffle(col); cols.append(col)
    M = descenso(cols)
    S = [sum(M[i][a] for i in range(n)) for a in range(N)]
    mk = mk_todos([[v / N for v in c] for c in cnts])
    ok = all(sum(max(s - k, 0) for s in S) / N <= mk[k] + 1e-9 for k in mk)
    mu = sum(S) / N
    tab[(ok, mu >= 3)] = tab.get((ok, mu >= 3), 0) + 1
    if not ok and len(malos) < 3: malos.append((cnts, sorted(S)))
print("(Sigma-CM es minimo, mu>=3):", tab); print(malos)
