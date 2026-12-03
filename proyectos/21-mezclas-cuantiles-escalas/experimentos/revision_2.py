"""Revisión 2 del proyecto 21: contraejemplo para n >= 3 (PRUEBA_n3.md). Código propio (no importa exp05–exp10).
  A  F válida (masa 1, alpha >= beta), lambda en Delta_n, gamma = (1..1) = (1/n)11^T (n lambda).
  C  Construcción explícita para n = 3..8 (exacta, fractions): cabezas suman c, colas útiles en el escalón beta,
     densidades que recibe cada cabeza <= capacidad, marginales reconstruidas = F^{escala} exactas, sobrantes >= 0
     con igual masa; Monte Carlo de la construcción para n = 3 y 4 (sumas y marginales).
  D  Fórmula de la diferencia (sympy) y n = 3: 7/12 vs 1/2. Relajación LP propia por celdas (cota superior del átomo)
     en n = 3 para los dos lados: N = 16, 32, 64.
  E  Prop. 2 (uniformes): beta = alpha = 1 viola beta <= 1/(n(1-s)+s); y si beta supera la cota, la capacidad falla.
"""
from fractions import Fraction as Fr

import numpy as np
import sympy as sp
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
from scipy.stats import kstest

OK = True


def check(c, msg):
    global OK
    print(("OK    " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


def datos(n, beta):
    s = Fr(1, 2 * (n - 1)); alpha = (1 - beta * (1 - s)) / s
    lam = [s] * (n - 1) + [Fr(1, 2)]
    esc = [n * l for l in lam]
    return s, alpha, lam, esc, n * s


def construccion(n, beta):
    """Devuelve, por componente k: (h_k, densidad recibida en la cabeza, densidad de la cola útil, masa m_k, capacidad)."""
    s, alpha, lam, esc, c = datos(n, beta)
    h = [e * s for e in esc]
    m = [beta * (c / e - s) for e in esc]
    out = []
    for k in range(n):
        dens_cabeza = sum(m[j] for j in range(n) if j != k) / h[k]
        out.append(dict(h=h[k], esc=esc[k], cab=dens_cabeza, cap=alpha / esc[k], cola=m[k] / (c - h[k]), m=m[k]))
    return s, alpha, c, h, m, out


# ============================================================ A
print("== A ==")
for n in range(3, 9):
    s = Fr(1, 2 * (n - 1)); bmax = 1 / (n * (1 - s) + s)
    for beta in (bmax, bmax / 2, Fr(1, 3) if n == 3 else bmax * Fr(2, 3)):
        s, alpha, lam, esc, c = datos(n, beta)
        ok = (alpha * s + beta * (1 - s) == 1 and alpha >= beta and sum(lam) == 1 and all(l >= 0 for l in lam) and c <= 1
              and all(sum(Fr(1, n) * n * l for l in lam) == 1 for _ in [0]))
        if not ok: check(False, f"n={n} beta={beta}")
check(True, "n = 3..8, beta en {cota, cota/2, otro}: masa 1, alpha >= beta, lambda en Delta_n, c = ns <= 1; "
            "gamma = (1,...,1) = (1/n)11^T (n lambda), así que gamma ≺ n lambda y (i) cae con lambda' = n lambda")
s3, a3, l3, e3, c3 = datos(3, Fr(1, 3))
check((a3, s3, l3, c3) == (3, Fr(1, 4), [Fr(1, 4), Fr(1, 4), Fr(1, 2)], Fr(3, 4)), "n = 3: alpha = 3, s = 1/4, lambda = (1/4,1/4,1/2), c = 3/4")

# ============================================================ C
print("== C: construcción ==")
for n in range(3, 9):
    s_ = Fr(1, 2 * (n - 1)); bmax = 1 / (n * (1 - s_) + s_)
    for beta in (bmax, Fr(1, 3) if n == 3 else bmax / 2):
        s, alpha, c, h, m, out = construccion(n, beta)
        cond = [sum(h) == c]
        for k, o in enumerate(out):
            e = o["esc"]
            cond.append(c <= e)                                  # la cola útil [h_k, c] está dentro del soporte
            cond.append(o["cola"] == beta / e)                   # la cola útil es exactamente el escalón beta
            cond.append(o["cab"] <= o["cap"])                    # capacidad de la cabeza
            # sobrante: cabeza (cap - cab) h_k  +  (c, e] con densidad beta/e
            sobr = (o["cap"] - o["cab"]) * o["h"] + (e - c) * beta / e
            cond.append(sobr == 1 - sum(m))
            # marginal total = cabeza cap*h + cola beta/e (e - h) = 1
            cond.append(o["cap"] * o["h"] + beta / e * (e - o["h"]) == 1)
        cond.append(sum(m) == beta * ((n - 1) * (1 - s) + s))
        check(all(cond), f"n={n}, beta={beta}: cabezas suman c, colas = escalón beta, capacidad, sobrantes iguales "
                         f"({1 - sum(m)}), P(T=c) = {sum(m)}; derecha <= {n * beta / 2}")


def simular(n, beta, N=400000, seed=1):
    s, alpha, c, h, m, out = construccion(n, beta)
    rng = np.random.default_rng(seed)
    hf = np.array([float(x) for x in h]); mf = np.array([float(x) for x in m]); cf = float(c)
    esc = np.array([float(o["esc"]) for o in out])
    caso = rng.choice(n + 1, size=N, p=list(mf) + [1 - mf.sum()])
    X = np.zeros((N, n))
    for j in range(n):
        I = caso == j; k_ = I.sum()
        u = rng.uniform(size=k_)
        Xj = cf - u * (cf - hf[j])                          # uniforme en [h_j, c]
        for k in range(n):
            X[I, k] = Xj if k == j else u * hf[k]
    # sobrante de cada componente: mezcla de cabeza (densidad cap-cab) y (c, esc] (densidad beta/esc), independiente
    I = caso == n; k_ = I.sum()
    for k, o in enumerate(out):
        wcab = float((o["cap"] - o["cab"]) * o["h"]); wcol = float((o["esc"] - c) * beta / o["esc"])
        tot = wcab + wcol
        pick = rng.uniform(size=k_) < wcab / tot
        X[I, k] = np.where(pick, rng.uniform(size=k_) * hf[k], cf + rng.uniform(size=k_) * (esc[k] - cf))
    # cdf de F^e
    def cdf(x, e):
        z = np.clip(x / e, 0, 1)
        return np.where(z < float(s), float(alpha) * z, float(alpha * s) + float(beta) * (z - float(s)))
    ps = [kstest(X[:, k], lambda x, e=esc[k]: cdf(x, e)).pvalue for k in range(n)]
    frac = np.mean(np.abs(X.sum(1) - cf) < 1e-12)
    return ps, frac, float(sum(m))


for n, beta in [(3, Fr(1, 3)), (4, Fr(1, 4))]:
    ps, frac, teo = simular(n, beta)
    check(min(ps) > 1e-3 and abs(frac - teo) < 4e-3, f"Monte Carlo n={n}, beta={beta}: p-valores KS {', '.join(f'{p:.2f}' for p in ps)}; "
                                                       f"P(suma = c) = {frac:.4f} (teórico {teo:.4f})")

# ============================================================ D
print("== D: diferencia y LP ==")
nn, b = sp.symbols("n beta", positive=True)
ss = 1 / (2 * (nn - 1))
check(sp.simplify(b * ((nn - 1) * (1 - ss) + ss) - nn * b / 2 - b * ((nn - 3) / 2 + 1 / (2 * (nn - 1)))) == 0,
      "beta[(n-1)(1-s)+s] - n beta/2 = beta[(n-3)/2 + 1/(2(n-1))]")
check(Fr(1, 3) * (2 * Fr(3, 4) + Fr(1, 4)) == Fr(7, 12), "n = 3, beta = 1/3: 7/12 contra <= 1/2")


def lp_relajado(dens, N, C):
    """Cota superior de max P(X1+X2+X3 = C/N): masas w(k1,k2,k3) en celdas con k1+k2+k3 in {C-2, C-1, C},
    con marginales de celda <= masa de la celda. dens[i][k] = masa de la celda k de la componente i."""
    L = [len(d) for d in dens]
    trip = [(a, b_, C2 - a - b_) for C2 in (C - 2, C - 1, C) for a in range(L[0]) for b_ in range(L[1])
            if 0 <= C2 - a - b_ < L[2]]
    nv = len(trip)
    A = lil_matrix((sum(L), nv)); bb = np.concatenate([np.array(d, float) for d in dens])
    off = [0, L[0], L[0] + L[1]]
    for v, t in enumerate(trip):
        for i in range(3): A[off[i] + t[i], v] = 1
    r = linprog(-np.ones(nv), A_ub=A.tocsr(), b_ub=bb, bounds=(0, None), method="highs")
    return -r.fun


def celdas(e, alpha, beta, s, N):
    """masas por celda de 1/N de F^e (soporte [0, e])."""
    K = int(e * N); out = []
    for k in range(K):
        a0, a1 = Fr(k, N) / e, Fr(k + 1, N) / e        # en la escala de Z
        lo = max(Fr(0), min(a0, s)); hi = max(Fr(0), min(a1, s))
        out.append(float(alpha * (hi - lo) + beta * (max(a1, s) - max(a0, s))))
    return out


s, alpha, lam, esc, c = datos(3, Fr(1, 3))
for N in (16, 32, 64):
    C = int(c * N)
    izq = lp_relajado([celdas(e, alpha, Fr(1, 3), s, N) for e in esc], N, C)
    der = lp_relajado([celdas(Fr(1), alpha, Fr(1, 3), s, N) for _ in range(3)], N, C)
    check(izq >= 7 / 12 - 1e-9 and der >= 0.5 - 1e-9, f"N={N}: relajación (cota superior) izquierda {izq:.5f} (>= 7/12 = 0.58333), derecha {der:.5f} (-> 1/2)")

# ============================================================ E
print("== E: Prop. 2 ==")
res = []
for n in range(3, 9):
    s_ = Fr(1, 2 * (n - 1)); bmax = 1 / (n * (1 - s_) + s_); bexacta = 1 / (n * (1 - s_))
    _, _, _, _, _, o1 = construccion(n, bexacta)
    _, _, _, _, _, o2 = construccion(n, bexacta * Fr(101, 100))
    res.append(bmax < bexacta < 1 and all(o["cab"] <= o["cap"] for o in o1) and any(o["cab"] > o["cap"] for o in o2))
check(all(res), "n = 3..8: la capacidad vale EXACTAMENTE hasta beta = 1/(n(1-s)) (la más exigida es la cabeza n, que no "
                "recibe su propia m_n = beta s); la hipótesis del texto, 1/(n(1-s)+s), es suficiente pero no óptima "
                "(n = 3: 4/9 contra 2/5). Las dos cotas son < 1: el uniforme (alpha = beta = 1) queda fuera, compatible con la Prop. 2")
s, alpha, c, h, m, out = construccion(3, Fr(4, 9))
check(sum(m) == Fr(7, 9) * 1 and 3 * Fr(4, 9) / 2 == Fr(2, 3), f"n = 3 con beta = 4/9 (alpha = 7/3): izquierda {sum(m)} contra derecha <= 2/3")
print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
