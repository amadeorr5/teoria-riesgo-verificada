"""exp01: KLW (MOR 2024) pregunta 4, en exacto (Fraction).
Con M simétrico alcanza con acoplamientos intercambiables (simetrizar no sube el sup), y una JM simetrizada sigue siendo JM.
Un acoplamiento intercambiable de n copias de F (F uniforme en {0..m-1}) es una mezcla de leyes uniformes sobre órbitas
(multiconjuntos de tamaño n). Con |K| = k fijo, el objetivo depende sólo de la ley de S_k = suma de k coordenadas.
Se enumeran exactamente los vértices del politopo de órbitas (todos y sólo los de suma c = n(m-1)/2), y se calcula
min E f(S_k) en cada uno.
Uso: python exp01_vertices.py n m k
"""
import itertools, sys
from fractions import Fraction as Fr
from math import comb

def orbitas(n, m):
    return list(itertools.combinations_with_replacement(range(m), n))

def marg(o, m):  # P(X_1 = a) bajo la uniforme en la órbita
    n = len(o); return [Fr(o.count(a), n) for a in range(m)]

def ley_Sk(o, k):  # ley de la suma de k coordenadas, promediando sobre k-subconjuntos de posiciones
    n = len(o); d = {}
    for K in itertools.combinations(range(n), k):
        s = sum(o[i] for i in K); d[s] = d.get(s, 0) + Fr(1, comb(n, k))
    return d

def resolver(A, b):  # Gauss exacto, A cuadrada; None si singular
    n = len(A); M = [row[:] + [bb] for row, bb in zip(A, b)]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return None
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                t = M[r][c] / M[c][c]; M[r] = [x - t * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

def vertices(orbs, m):
    """Vértices de {w >= 0 : sum_o w_o marg(o) = uniforme}. Restricciones: m ecuaciones (una redundante con la masa total,
    que está implícita porque las marginales suman 1). Rango m. Soportes de tamaño <= m con columnas independientes."""
    cols = [marg(o, m) for o in orbs]; target = [Fr(1, m)] * m
    out = set()
    for r in range(1, m + 1):
        for S in itertools.combinations(range(len(orbs)), r):
            # resolver sistema m x r por mínimos: elegir r filas independientes
            for rows in itertools.combinations(range(m), r):
                A = [[cols[j][i] for j in S] for i in rows]
                w = resolver(A, [target[i] for i in rows])
                if w is None: continue
                if all(x >= 0 for x in w) and all(sum(cols[j][i] * x for j, x in zip(S, w)) == target[i] for i in range(m)):
                    out.add(tuple(sorted((S[t], w[t]) for t in range(r) if w[t] != 0)))
                break
    return [dict(v) for v in out]

def ley_mezcla(v, orbs, k):
    d = {}
    for j, w in v.items():
        for s, p in ley_Sk(orbs[j], k).items(): d[s] = d.get(s, 0) + w * p
    return d

if __name__ == "__main__":
    n, m, k = map(int, sys.argv[1:4])
    orbs = orbitas(n, m); c = Fr(n * (m - 1), 2)
    V = vertices(orbs, m)
    VJ = vertices([o for o in orbs if sum(o) == c], m) if c.denominator == 1 else []
    orbsJ = [o for o in orbs if sum(o) == c]
    leyes = sorted({tuple(sorted(ley_mezcla(v, orbs, k).items())) for v in V})
    leyesJ = sorted({tuple(sorted(ley_mezcla(v, orbsJ, k).items())) for v in VJ})
    print(f"n={n} m={m} k={k}: {len(orbs)} orbitas, {len(V)} vertices ({len(leyes)} leyes de S_k); JM: {len(orbsJ)} orbitas, {len(VJ)} vertices ({len(leyesJ)} leyes)")
    def fmt(L): return "{" + ", ".join(f"{s}:{p}" for s, p in L) + "}"
    for L in leyesJ: print("  JM  ", fmt(L))
    tests = [("x^2", lambda x: x * x)] + [(f"(x-{t})_+", (lambda t: lambda x: max(0, x - t))(t)) for t in range(1, k * (m - 1))]
    for name, f in tests:
        val = lambda L: sum(p * f(s) for s, p in L)
        a = min(leyes, key=val); b = min(leyesJ, key=val)
        print(f"  f={name}: min sobre todos = {val(a)}  min sobre JM = {val(b)}  {'BRECHA' if val(a) < val(b) else 'igual'}   argmin ley={fmt(a)}")
