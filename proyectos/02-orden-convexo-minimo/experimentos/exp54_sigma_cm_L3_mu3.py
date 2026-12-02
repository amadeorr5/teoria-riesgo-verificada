"""Experimento 54 (intento 34): pmf decrecientes, L_i <= 3, mu >= 3. ¿Todo acoplamiento Σ-CM (descenso de
intercambios, exp52) tiene S en {c, c+1}?  Y con L_i <= 2: ¿todo Σ-CM es de dos puntos? (Daría otra prueba del Teorema A.)"""
import random, sys, math
from exp52_sigma_cm import descenso, N
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 54)
def dec_ent(L):
    while True:
        w = sorted([rng.randint(1, 10) for _ in range(L + 1)], reverse=True); s = sum(w)
        c = [v * N // s for v in w]; c[0] += N - sum(c)
        if all(c[j] >= c[j + 1] for j in range(L)) and c[-1] > 0: return c
for Lmax, mumin in ((2, 0), (3, 3)):
    tab = {}; malos = []
    for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 80):
        n = rng.randint(3, 5); cnts = [dec_ent(rng.randint(1, Lmax)) for _ in range(n)]
        mu = sum(j * v for c in cnts for j, v in enumerate(c)) / N
        if mu < mumin or sum(N - c[0] for c in cnts) <= N or abs(mu - round(mu)) < 1e-9: continue
        cols = []
        for c in cnts:
            col = [j for j, v in enumerate(c) for _ in range(v)]; rng.shuffle(col); cols.append(col)
        M = descenso(cols); S = [sum(M[i][a] for i in range(n)) for a in range(N)]
        cc = math.floor(mu); ok = all(s in (cc, cc + 1) for s in S)
        tab[ok] = tab.get(ok, 0) + 1
        if not ok and len(malos) < 2: malos.append((cnts, sorted(S)))
    print("Lmax", Lmax, "mu>=", mumin, "Sigma-CM de dos puntos:", tab, malos)
