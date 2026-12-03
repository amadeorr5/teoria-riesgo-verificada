"""Utilidades exactas para asociación negativa (NA) de leyes con soporte finito.

Ley: dict {tupla entera: Fraction}. NA <=> para toda bipartición (A, B) de [n]
y todo par de conjuntos superiores U (en la grilla de X_A) y V (en la de X_B):
P(X_A in U, X_B in V) <= P(X_A in U) P(X_B in V).
(Toda f creciente es mezcla positiva de indicadoras de superiores, más una constante;
basta A ∪ B = [n] porque una función de menos coordenadas es caso particular.)
"""
from fractions import Fraction
from itertools import product, permutations, combinations
from functools import lru_cache


@lru_cache(maxsize=None)
def superiores(vals, d):
    """Conjuntos superiores de vals^d (vals tupla ordenada), como frozensets."""
    if d == 0:
        return (frozenset(), frozenset([()]))
    sub = superiores(vals, d - 1)
    # U se corta en rebanadas U_v = {y : (v, y) in U}, crecientes en v
    res = []
    def rec(i, prev, acc):
        if i == len(vals):
            res.append(frozenset(acc))
            return
        for S in sub:
            if prev <= S:
                rec(i + 1, S, acc + [(vals[i],) + y for y in S])
    rec(0, frozenset(), [])
    return tuple(res)


def biparticiones(n):
    idx = list(range(n))
    for r in range(1, n):
        for A in combinations(idx, r):
            B = tuple(i for i in idx if i not in A)
            if A < B or len(A) < len(B) or True:
                yield A, B


def peor_cov(ley, vals=None, solo=None):
    """Máximo de P(U∩V) − P(U)P(V) sobre biparticiones y superiores. NA <=> <= 0.
    Devuelve (max, (A, B, U, V))."""
    n = len(next(iter(ley)))
    if vals is None:
        vals = tuple(sorted({x for v in ley for x in v}))
    mejor = (None, None)
    vistos = set()
    for A, B in biparticiones(n):
        key = (A, B) if A < B else (B, A)
        if key in vistos:
            continue
        vistos.add(key)
        if solo is not None and (len(A), len(B)) not in solo and (len(B), len(A)) not in solo:
            continue
        mA, mB, mAB = {}, {}, {}
        for x, p in ley.items():
            a = tuple(x[i] for i in A); b = tuple(x[i] for i in B)
            mA[a] = mA.get(a, 0) + p
            mB[b] = mB.get(b, 0) + p
            mAB[(a, b)] = mAB.get((a, b), 0) + p
        UA = [U for U in superiores(vals, len(A)) if 0 < len(U) < len(vals) ** len(A)]
        UB = [V for V in superiores(vals, len(B)) if 0 < len(V) < len(vals) ** len(B)]
        pA = [sum(mA.get(a, 0) for a in U) for U in UA]
        pB = [sum(mB.get(b, 0) for b in V) for V in UB]
        for i, U in enumerate(UA):
            if pA[i] == 0 or pA[i] == 1:
                continue
            filas = {}
            for (a, b), p in mAB.items():
                if a in U:
                    filas[b] = filas.get(b, 0) + p
            for j, V in enumerate(UB):
                c = sum(p for b, p in filas.items() if b in V) - pA[i] * pB[j]
                if mejor[0] is None or c > mejor[0]:
                    mejor = (c, (A, B, U, V))
    return mejor


def orbita(v):
    """Ley uniforme sobre las permutaciones (con multiplicidad) del vector v."""
    ps = list(permutations(v))
    ley = {}
    for p in ps:
        ley[p] = ley.get(p, 0) + Fraction(1, len(ps))
    return ley


def mezcla(pares):
    ley = {}
    for w, l in pares:
        for x, p in l.items():
            ley[x] = ley.get(x, 0) + w * p
    return {x: p for x, p in ley.items() if p != 0}


def simetrizar(ley):
    n = len(next(iter(ley)))
    ps = list(permutations(range(n)))
    return mezcla([(Fraction(1, len(ps)), {tuple(x[s] for s in pi): p for x, p in ley.items()}) for pi in ps])


def marginales(ley):
    n = len(next(iter(ley)))
    out = []
    for i in range(n):
        m = {}
        for x, p in ley.items():
            m[x[i]] = m.get(x[i], 0) + p
        out.append(dict(sorted(m.items())))
    return out


# ---------- versión rápida en coma flotante (para barrer; los candidatos se certifican con peor_cov) ----------
import numpy as np
from itertools import product as _prod

class ChequeoNA:
    """Precomputa, para n y valores dados, las matrices de indicadoras de superiores
    de cada bipartición. max_cov(p) recibe p como vector sobre vals^n (orden de product)."""
    def __init__(self, n, vals, tipos=None):
        self.n, self.vals = n, tuple(vals)
        self.grid = list(_prod(self.vals, repeat=n))
        self.pos = {x: i for i, x in enumerate(self.grid)}
        k = len(self.vals)
        self.bips = []
        vistos = set()
        for A, B in biparticiones(n):
            key = tuple(sorted([A, B]))
            if key in vistos:
                continue
            vistos.add(key)
            if tipos is not None and tuple(sorted((len(A), len(B)))) not in tipos:
                continue
            gA = list(_prod(self.vals, repeat=len(A))); gB = list(_prod(self.vals, repeat=len(B)))
            iA = {a: i for i, a in enumerate(gA)}; iB = {b: i for i, b in enumerate(gB)}
            UA = [U for U in superiores(self.vals, len(A)) if 0 < len(U) < len(gA)]
            UB = [U for U in superiores(self.vals, len(B)) if 0 < len(U) < len(gB)]
            IA = np.array([[1.0 if a in U else 0.0 for a in gA] for U in UA])
            IB = np.array([[1.0 if b in U else 0.0 for b in gB] for U in UB])
            ra = np.array([iA[tuple(x[i] for i in A)] for x in self.grid])
            rb = np.array([iB[tuple(x[i] for i in B)] for x in self.grid])
            self.bips.append((A, B, IA, IB, ra, rb, len(gA), len(gB), UA, UB))

    def vector(self, ley):
        p = np.zeros(len(self.grid))
        for x, w in ley.items():
            p[self.pos[x]] += float(w)
        return p

    def max_cov(self, p, detalle=False):
        mejor, arg = -np.inf, None
        for (A, B, IA, IB, ra, rb, nA, nB, UA, UB) in self.bips:
            M = np.zeros((nA, nB))
            np.add.at(M, (ra, rb), p)
            C = IA @ M @ IB.T - np.outer(IA @ M.sum(1), IB @ M.sum(0))
            i, j = np.unravel_index(np.argmax(C), C.shape)
            if C[i, j] > mejor:
                mejor, arg = C[i, j], (A, B, UA[i], UB[j])
        return (mejor, arg) if detalle else mejor
