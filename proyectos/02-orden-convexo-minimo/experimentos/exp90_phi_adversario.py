"""Intento 63: búsqueda de contraejemplos a la conjetura Φ (fórmula de particiones para φ_k).

φ_k(p) = min_π E(S-k)_+ (LP).  Ψ_k(p) = max sobre particiones de Σ_B g_k(B), con g_k({i}) = E(X_i-k)_+,
g_k({i,j}) = valor contramonótono (exacto para dos componentes), g_k(B) = μ_B - k si |B| >= 3.
Ψ_k <= φ_k siempre (superaditividad).  Conjetura Φ: igualdad para pmf no crecientes.

Las pmf no crecientes en {0..L} se parametrizan por pesos w sobre los vértices U_0..U_L.
Modos:
  vert  L nmax          todas las tuplas de uniformes U_{k_1..k_n}, n = 2..nmax
  grilla L n q          cada componente en la grilla de pesos j/q del símplex (multiconjuntos de componentes)
  azar  L n N semilla   N familias al azar con pesos ralos (pocos vértices por componente)
  sube  L n N semilla   ascenso: maximiza φ_k - Ψ_k perturbando los pesos desde puntos al azar
Con PHI2=1 la comparación es contra Φ'' (exp90_psi_reflejada.py, con umbrales).
Imprime cada familia con brecha > 1e-7 (candidata) y un resumen."""
import sys, itertools, random
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize
from lp_comun import armar

def pmf_de_pesos(w, L):
    return [sum(w[k] / (k + 1) for k in range(v, L + 1)) for v in range(L + 1)]

def phis(margs):
    puntos, S, A, b = armar(margs)
    out = {}
    for k in range(1, int(S.max())):
        c = np.maximum(S - k, 0).astype(float)
        r = optimize.linprog(c, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
        out[k] = r.fun
    return out

def ESk(m, k): return sum(max(v - k, 0) * p for v, p in enumerate(m))
def mu(m): return sum(v * p for v, p in enumerate(m))

def contra(m1, m2, k):
    F1 = np.cumsum([float(x) for x in m1]); F2 = np.cumsum([float(x) for x in m2])
    cortes = sorted(set([0.0, 1.0] + [min(max(x, 0.0), 1.0) for x in F1] + [min(max(1 - x, 0.0), 1.0) for x in F2]))
    tot = 0.0
    for a, b in zip(cortes, cortes[1:]):
        u = (a + b) / 2
        x = int(np.searchsorted(F1, u, side="left")); y = int(np.searchsorted(F2, 1 - u, side="left"))
        tot += (b - a) * max(x + y - k, 0)
    return tot

def particiones(s):
    if not s: yield []; return
    a = s[0]
    for p in particiones(s[1:]):
        yield [[a]] + p
        for i in range(len(p)): yield p[:i] + [[a] + p[i]] + p[i + 1:]

def psi(margs, k):
    best = 0.0
    for P in particiones(list(range(len(margs)))):
        val = 0.0
        for B in P:
            if len(B) == 1: val += float(ESk(margs[B[0]], k))
            elif len(B) == 2: val += contra(margs[B[0]], margs[B[1]], k)
            else: val += float(sum(mu(margs[i]) for i in B)) - k
        best = max(best, val)
    return best

def brecha(margs):
    ph = phis(margs)
    if not ph: return (0.0, None)
    import os
    if os.environ.get("PHI2") == "1":      # comparar con Φ'' (reflexión + umbrales) en vez de Φ
        import exp90_psi_reflejada as R
        R.UMBRAL = True; lam = R.lam_familia(margs)
        return max((ph[k] - lam(k), k) for k in ph)
    return max((ph[k] - psi(margs, k), k) for k in ph)

def informe(etiqueta, w_list, margs, g):
    print("CANDIDATA", etiqueta, "brecha=%.3e k=%s" % g, "pesos=", [[str(Fr(x).limit_denominator(1000)) for x in w] for w in w_list], flush=True)

def simplex_grilla(L, q):
    for c in itertools.product(range(q + 1), repeat=L + 1):
        if sum(c) == q: yield tuple(Fr(x, q) for x in c)

if __name__ == "__main__":
    modo, L = sys.argv[1], int(sys.argv[2])
    peor = (0.0, None, None); cuenta = 0; cand = 0
    def probar(w_list, etiqueta=""):
        global peor, cuenta, cand
        margs = [pmf_de_pesos([float(x) for x in w], L) for w in w_list]
        g = brecha(margs); cuenta += 1
        if g[0] > peor[0]: peor = (g[0], g[1], w_list)
        if g[0] > 1e-7: cand += 1; informe(etiqueta, w_list, margs, g)
        return g[0]
    if modo == "vert":
        nmax = int(sys.argv[3])
        for n in range(2, nmax + 1):
            for ks in itertools.combinations_with_replacement(range(1, L + 1), n):
                probar([[1 if j == k else 0 for j in range(L + 1)] for k in ks], "vert")
    elif modo == "grilla":
        n, q = int(sys.argv[3]), int(sys.argv[4])
        pts = list(simplex_grilla(L, q))
        pts = [p for p in pts if p[0] < 1]           # sin la componente nula
        for comb in itertools.combinations_with_replacement(range(len(pts)), n):
            probar([pts[i] for i in comb], "grilla")
    elif modo in ("azar", "sube"):
        n, N, sem = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
        rnd = random.Random(sem)
        def w_azar():
            w = [0.0] * (L + 1)
            for _ in range(rnd.choice([1, 2, 2, 3])): w[rnd.randint(1, L)] += rnd.random()
            if rnd.random() < 0.5: w[0] += rnd.random() * 0.5
            s = sum(w); return [x / s for x in w]
        for it in range(N):
            ws = [w_azar() for _ in range(n)]
            g = probar(ws, "azar")
            if modo == "sube":
                paso = 0.2
                for _ in range(60):
                    nuevo = []
                    for w in ws:
                        v = [max(0.0, x + rnd.gauss(0, paso) * (rnd.random() < 0.5)) for x in w]
                        s = sum(v) or 1.0; nuevo.append([x / s for x in v])
                    g2 = probar(nuevo, "sube")
                    if g2 >= g: ws, g = nuevo, g2
                    else: paso *= 0.97
    print("modo=%s L=%d: %d familias, %d candidatas (brecha > 1e-7); peor brecha %.3e en k=%s" % (modo, L, cuenta, cand, peor[0], peor[1]), flush=True)
