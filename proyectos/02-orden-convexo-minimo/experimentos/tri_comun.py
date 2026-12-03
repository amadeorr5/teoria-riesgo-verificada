# Proyecto 02, triangulo_uniformes.md: utilidades comunes (código propio, no depende de exp88).
# acoplar(margs, objetivos): busca por LP (HiGHS) un acoplamiento de las pmf margs (listas de Fraction)
# con suma en el conjunto objetivos; si lo encuentra, lo re-resuelve en Fraction sobre el soporte y lo
# verifica de forma EXACTA (marginales, no negatividad, sumas). Devuelve dict punto->peso o None.
from fractions import Fraction as Fr
import itertools
import numpy as np
from scipy import optimize

def U(k): return [Fr(1, k + 1)] * (k + 1)

def mezcla(lam, a, b):
    p = [Fr(0)] * (b + 1)
    for v in range(a + 1): p[v] += lam / (a + 1)
    for v in range(b + 1): p[v] += (1 - lam) / (b + 1)
    return p

def puntos(margs, objetivos):
    sops = [[v for v, p in enumerate(m) if p > 0] for m in margs]
    lo, hi = min(objetivos), max(objetivos)
    out = []
    def rec(i, pref, s):
        if i == len(margs):
            if s in objetivos: out.append(tuple(pref))
            return
        rmax = sum(max(x) for x in sops[i + 1:])
        for v in sops[i]:
            if s + v + rmax >= lo and s + v <= hi: rec(i + 1, pref + [v], s + v)
    rec(0, [], 0)
    return out

def _filas(margs, pts):
    F, b = [], []
    for i, m in enumerate(margs):
        for v, p in enumerate(m):
            if p > 0:
                F.append([1 if x[i] == v else 0 for x in pts]); b.append(p)
    return F, b

def _exacto(F, b, cols):
    # resuelve F[:,cols] y = b en Fraction (mínimos: eliminación gaussiana; y libre = 0)
    m, n = len(F), len(cols)
    M = [[Fr(F[r][c]) for c in cols] + [Fr(b[r])] for r in range(m)]
    piv, row = [], 0
    for c in range(n):
        p = next((r for r in range(row, m) if M[r][c] != 0), None)
        if p is None: continue
        M[row], M[p] = M[p], M[row]
        inv = 1 / M[row][c]; M[row] = [x * inv for x in M[row]]
        for r in range(m):
            if r != row and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[row])]
        piv.append(c); row += 1
        if row == m: break
    if any(all(M[r][c] == 0 for c in range(n)) and M[r][n] != 0 for r in range(m)): return None
    y = [Fr(0)] * n
    for r, c in enumerate(piv): y[c] = M[r][n]
    return y

def acoplar(margs, objetivos):
    pts = puntos(margs, objetivos)
    if not pts: return None
    F, b = _filas(margs, pts)
    r = optimize.linprog(np.zeros(len(pts)), A_eq=np.array(F, float), b_eq=np.array([float(x) for x in b]),
                         bounds=(0, None), method='highs')
    if r.status != 0: return None
    cols = [j for j, v in enumerate(r.x) if v > 1e-11]
    y = _exacto(F, b, cols)
    if y is None or any(v < 0 for v in y): return None
    pi = {pts[j]: v for j, v in zip(cols, y) if v != 0}
    for i, m in enumerate(margs):
        for v, p in enumerate(m):
            if sum(w for x, w in pi.items() if x[i] == v) != p: return None
    assert all(sum(x) in objetivos for x in pi) and all(w > 0 for w in pi.values())
    assert sum(pi.values()) == 1
    return pi

def factible_lp(margs, objetivos):
    pts = puntos(margs, objetivos)
    if not pts: return False
    F, b = _filas(margs, pts)
    r = optimize.linprog(np.zeros(len(pts)), A_eq=np.array(F, float), b_eq=np.array([float(x) for x in b]),
                         bounds=(0, None), method='highs')
    return r.status == 0
