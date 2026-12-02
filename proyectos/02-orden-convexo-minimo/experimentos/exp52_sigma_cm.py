"""Experimento 52 (intento 31): ¿todo acoplamiento Σ-contramonótono (Puccetti-Wang) con pmf decrecientes en {0..3},
T > 1 y mu < 3 tiene S en {1,2,3}?  Se generan acoplamientos Σ-CM por descenso de intercambios en una grilla
de N átomos equiprobables (las pmf tienen denominador N): dos átomos a, b y un subconjunto I de coordenadas;
se intercambian las coordenadas de I si eso reduce estrictamente S_a^2 + S_b^2. Al terminar, el acoplamiento es Σ-CM."""
import itertools, random, sys
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 52)
N = 24
def dec_ent(L):
    while True:
        w = sorted((rng.randint(0, N) for _ in range(L)), reverse=True)
        c = [N - sum(w)] + w  # masa en 0 = resto
        if c[0] >= 0 and all(c[j] >= c[j + 1] for j in range(L)) and c[-1] > 0: return c
def descenso(cols):
    n = len(cols); M = [list(col) for col in cols]
    subs = [I for r in range(1, n) for I in itertools.combinations(range(n), r)]
    mejora = True
    while mejora:
        mejora = False
        S = [sum(M[i][a] for i in range(n)) for a in range(N)]
        for a in range(N):
            for b in range(a + 1, N):
                for I in subs:
                    d = sum(M[i][b] - M[i][a] for i in I)
                    na, nb = S[a] + d, S[b] - d
                    if na * na + nb * nb < S[a] ** 2 + S[b] ** 2:
                        for i in I: M[i][a], M[i][b] = M[i][b], M[i][a]
                        S[a], S[b] = na, nb; mejora = True
    return M
if __name__ == "__main__":
    tab = {}; malos = []
    for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 150):
        n = rng.randint(3, 4); cnts = [dec_ent(rng.randint(1, 3)) for _ in range(n)]
        mu = sum(j * v for c in cnts for j, v in enumerate(c)) / N
        T = sum(N - c[0] for c in cnts) / N
        if T <= 1 or mu >= 3: continue
        cols = []
        for c in cnts:
            col = [j for j, v in enumerate(c) for _ in range(v)]; rng.shuffle(col); cols.append(col)
        M = descenso(cols)
        S = [sum(M[i][a] for i in range(n)) for a in range(N)]
        ok = min(S) >= 1 and max(S) <= 3
        tab[ok] = tab.get(ok, 0) + 1
        if not ok and len(malos) < 3: malos.append((cnts, sorted(S)))
    print("Sigma-CM => S en {1,2,3}:", tab, malos)
