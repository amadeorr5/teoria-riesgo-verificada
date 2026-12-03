"""Intento 60: conjetura D_L por reducción a vértices + quitar pares iguales + verificación finita EXACTA.

D_L: pmf no crecientes en {0..L}, mu >= L  =>  existe acoplamiento con S en {floor mu, floor mu + 1}.

Reducción (ver DL.md):
 1. Para c >= L fijo, D(c) = {(p_1..p_n): hay acoplamiento con S en {c, c+1}} es convexo (mezcla con un
    mismo peso para todas las componentes).  P_c = (producto de los conos no crecientes) ∩ {c <= mu <= c+1}
    es un politopo; basta que sus VÉRTICES estén en D(c).  El cono de pmf no crecientes en {0..L} es el
    símplex con vértices U_k = uniforme en {0..k}.  Vértices de P_c:
      (A1) tuplas de uniformes con m = sum k_i / 2 en [c, c+1]          -> S en {floor m, ceil m};
      (A2) tuplas de uniformes salvo UNA componente lam U_a + (1-lam) U_b (arista del símplex), con mu = M
           entero (M = c o c+1)                                          -> S = M constante.
 2. Las componentes U_0 son 0 y se quitan.  Dos uniformes iguales U_v, U_v se acoplan contramonótonas con
    suma constante v: si la familia sin ese par sigue con media >= L, basta probar la familia reducida.
    Quedan las familias IRREDUCIBLES: para todo valor v repetido entre las uniformes, media - v < L.
    Eso acota: o no hay repetidos (suma de k <= L(L+1)/2) o media < 2L.
 3. Cada familia irreducible se verifica con un acoplamiento EXACTO (Fraction) con soporte en las sumas
    admitidas: LP en flotante (HiGHS) sobre los puntos admitidos, soporte, sistema exacto, chequeo >= 0
    y marginales exactas.
Uso: exp88_DL_vertices.py L [umbral]   (umbral = L por defecto; umbral < L es el control negativo: debe fallar)"""
import sys, itertools
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize
from certificado import _resolver_exacto

def U(k, L): return [Fr(1, k + 1) if v <= k else Fr(0) for v in range(L + 1)]

def multiconjuntos(L, smax):
    def rec(vmax, resto):
        yield ()
        for v in range(min(vmax, resto), 0, -1):
            for t in rec(v, resto - v): yield (v,) + t
    return rec(L, smax)

def puntos_admitidos(margs, objetivos):
    sops = [[v for v, p in enumerate(m) if p > 0] for m in margs]
    out = []
    def rec(i, pref, s):
        if i == len(margs):
            if s in objetivos: out.append(tuple(pref))
            return
        resto_max = sum(max(x) for x in sops[i + 1:])
        for v in sops[i]:
            if s + v + resto_max >= min(objetivos) and s + v <= max(objetivos): rec(i + 1, pref + [v], s + v)
    rec(0, [], 0)
    return out

def acoplar_exacto(margs, objetivos):
    pts = puntos_admitidos(margs, objetivos)
    if not pts: return None
    filas, b = [], []
    for i, m in enumerate(margs):
        for v, p in enumerate(m):
            if p > 0:
                filas.append([1.0 if x[i] == v else 0.0 for x in pts]); b.append(float(p))
    r = optimize.linprog(np.zeros(len(pts)), A_eq=np.array(filas), b_eq=np.array(b), bounds=(0, None), method="highs")
    if r.status != 0: return None
    sop = [j for j, v in enumerate(r.x) if v > 1e-12]
    sol = _resolver_exacto(pts, margs, sop, r.x)
    if sol is None: return None
    pi = {pts[j]: s for j, s in zip(sop, sol) if s}
    # verificación exacta
    for i, m in enumerate(margs):
        for v, p in enumerate(m):
            if sum(w for x, w in pi.items() if x[i] == v) != p: return None
    assert all(sum(x) in objetivos for x in pi) and all(w > 0 for w in pi.values())
    return pi

def irreducible(ks, media, TH):
    rep = {v for v in ks if ks.count(v) >= 2}
    return all(media - v < TH for v in rep)

if __name__ == "__main__":
    L = int(sys.argv[1]); TH = int(sys.argv[2]) if len(sys.argv) > 2 else L
    smax = max(4 * L - 1, L * (L + 1) // 2)
    n1 = n2 = 0; fallas = []
    for ks in multiconjuntos(L, smax):
        m = Fr(sum(ks), 2)
        # (A1)
        if m >= TH and irreducible(ks, m, TH):
            obj = {int(m)} if m.denominator == 1 else {int(m), int(m) + 1}
            n1 += 1
            if acoplar_exacto([U(k, L) for k in ks], obj) is None: fallas.append(("A1", ks)); print("FALLA A1", ks, flush=True)
        # (A2): una componente lam U_a + (1 - lam) U_b, media total M entera, lam en (0, 1)
        for a in range(0, L + 1):
            for b in range(a + 1, L + 1):
                lo, hi = m + Fr(a, 2), m + Fr(b, 2)
                for M in range(max(TH, int(lo) + 1 if lo.denominator == 1 else int(lo) + 1), int(hi) + (0 if hi.denominator == 1 else 1)):
                    if not (lo < M < hi) or not irreducible(ks, M, TH): continue
                    lam = (Fr(b, 2) - (M - m)) / Fr(b - a, 2)          # lam a/2 + (1-lam) b/2 = M - m
                    mix = [lam * x + (1 - lam) * y for x, y in zip(U(a, L), U(b, L))]
                    n2 += 1
                    if acoplar_exacto([U(k, L) for k in ks] + [mix], {M}) is None:
                        fallas.append(("A2", ks, a, b, M)); print("FALLA A2", ks, a, b, M, str(lam), flush=True)
    print("L=%d umbral=%d: (A1) %d familias irreducibles, (A2) %d; fallas: %d %s" % (L, TH, n1, n2, len(fallas), fallas[:10]), flush=True)
