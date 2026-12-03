"""Certificador exacto (racionales) de NA para leyes en vals^4.
- Biparticiones (1,3): para cada umbral t en X_i, máximo exacto de sum_{b in V} w(b) sobre superiores V
  de vals^3, por programación dinámica sobre capas (V se corta en rebanadas V_0 ⊆ V_1 ⊆ ... , cada una un
  superior de vals^2, enumerados).
- Biparticiones (2,2): enumeración completa de pares de superiores de vals^2.
Devuelve el máximo de P(U∩V) − P(U)P(V) (NA <=> <= 0) y un testigo."""
from fractions import Fraction as Fr
from itertools import product, permutations
from na import superiores

def max_superior3(w, vals):
    """max sobre superiores V de vals^3 de sum_{b in V} w[b]; w: dict b -> Fraction."""
    S2 = superiores(vals, 2)
    # valor de cada superior de vals^2 en la capa v (b = (v, y))
    capa = [[sum((w.get((v,) + y, 0) for y in U), Fr(0)) for U in S2] for v in vals]
    sub = [[j for j, U2 in enumerate(S2) if U <= U2] for U in S2]  # índices de superiores que contienen a U
    # V_v crece con v: V_{v} ⊆ V_{v+1}. DP de la última capa hacia atrás.
    best = list(capa[-1]); arg = [[j] for j in range(len(S2))]
    for v in range(len(vals) - 2, -1, -1):
        nb, na = [], []
        for i in range(len(S2)):
            j = max(sub[i], key=lambda j: best[j])
            nb.append(capa[v][i] + best[j]); na.append([i] + arg[j])
        best, arg = nb, na
    i = max(range(len(S2)), key=lambda i: best[i])
    V = frozenset((vals[l],) + y for l, j in enumerate(arg[i]) for y in S2[j])
    return best[i], V

def certificar(ley, vals):
    ley = {x: Fr(p) for x, p in ley.items() if p}
    peor = (None, None)
    # (1,3)
    for i in range(4):
        B = [j for j in range(4) if j != i]
        for t in vals[1:]:
            PU = sum(p for x, p in ley.items() if x[i] >= t)
            if PU in (0, 1): continue
            w = {}
            for x, p in ley.items():
                b = tuple(x[j] for j in B); w[b] = w.get(b, 0) + p * ((1 if x[i] >= t else 0) - PU)
            val, V = max_superior3(w, vals)
            if peor[0] is None or val > peor[0]: peor = (val, ('(1,3)', i, t, B, V))
    # (2,2)
    S2 = [U for U in superiores(vals, 2) if 0 < len(U) < len(vals) ** 2]
    for A, B in [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]:
        mA, mB, mAB = {}, {}, {}
        for x, p in ley.items():
            a = (x[A[0]], x[A[1]]); b = (x[B[0]], x[B[1]])
            mA[a] = mA.get(a, 0) + p; mB[b] = mB.get(b, 0) + p; mAB.setdefault(a, {}); mAB[a][b] = mAB[a].get(b, 0) + p
        pU = [sum((mA.get(a, 0) for a in U), Fr(0)) for U in S2]
        pV = [sum((mB.get(b, 0) for b in V), Fr(0)) for V in S2]
        for iu, U in enumerate(S2):
            if pU[iu] in (0, 1): continue
            fila = {}
            for a in U:
                for b, p in mAB.get(a, {}).items(): fila[b] = fila.get(b, 0) + p
            for iv, V in enumerate(S2):
                c = sum((p for b, p in fila.items() if b in V), Fr(0)) - pU[iu] * pV[iv]
                if peor[0] is None or c > peor[0]: peor = (c, ('(2,2)', A, B, U, V))
    return peor

def simetrizar4(ley):
    out = {}
    for x, p in ley.items():
        for pi in permutations(range(4)):
            y = tuple(x[s] for s in pi); out[y] = out.get(y, 0) + Fr(p) / 24
    return out
