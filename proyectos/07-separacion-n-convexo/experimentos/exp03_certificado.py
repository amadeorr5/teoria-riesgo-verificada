"""exp03 — Contraejemplo EXACTO a la Conjetura 5.1 con n = 4 (candidato de exp02, N = 5).

1. X racional (denominador 1000) y Y = vértice del LP de exp02, redondeado a racionales y corregido EXACTAMENTE
   para que E Y = E X y E Y^2 = E X^2.
2. Verificación EXACTA de X <=_{4-wcx} Y: momentos 1 y 2 iguales, E Y^3 > E X^3, y d(t) = E(Y-t)_+^3 - E(X-t)_+^3 >= 0
   en cada [j, j+1] (coeficientes de Bernstein >= 0 tras subdividir; fuera de [0,5] es trivial).
3. Certificado de Farkas: lambda_0..3, mu_t >= 0, nu_t >= 0 (t en una grilla) con
     psi(z) = sum lambda_k z^k + sum mu_t (z-t)_+^2 - sum nu_t (z-t)_+^3 <= 0  en [0, 5]  (Bernstein exacto)
     val = sum lambda_k E Y^k + sum mu_t E(X-t)_+^2 - sum nu_t E(Y-t)_+^3 > 0.
   Como todo Z con Z <=_{4-cx} Y vive en [min Y, max Y] (Lema 2 del TEOREMA), no existe Z.
"""
import numpy as np
from fractions import Fraction as F
from math import comb
from scipy.optimize import linprog
import sys, json
seed, N, it_obj = 2, 5, int(sys.argv[1]) if len(sys.argv) > 1 else 2
rng = np.random.default_rng(seed)
xs = np.arange(N + 1.0)
exec(open('exp02_busqueda_fina.py', encoding='utf-8').read().split("cand = 0")[0].split("seed, N, KY, KZ, TR")[0])
def sl(pts, t, k): return np.maximum(pts[None, :] - t[:, None], 0) ** k
# reproducir el candidato it_obj de exp02 (misma secuencia aleatoria)
import importlib.util
src = open('exp02_busqueda_fina.py', encoding='utf-8').read()
ns = {}
sys_argv = sys.argv; sys.argv = ['x', '2', str(N), '48', '8', '0']
exec(src.split("cand = 0")[0], ns); sys.argv = sys_argv
rng2 = ns['rng']
for it in range(it_obj + 1):
    p = rng2.dirichlet(np.ones(N + 1) * 0.5); q = ns['elegir_Y'](p)
P = [F(round(v * 1000)) / 1000 for v in p]; P[-1] = 1 - sum(P[:-1])
Q = [F(v).limit_denominator(10 ** 6) for v in q]
# corregir momentos 0,1,2 de Q usando tres soportes con masa positiva
sup = [i for i in range(N + 1) if Q[i] > F(1, 10 ** 4)][:3]
def mom(R, k): return sum(R[i] * F(i) ** k for i in range(N + 1))
target = [F(1), mom(P, 1), mom(P, 2)]
M = [[F(s) ** k for s in sup] for k in range(3)]
rhs = [target[k] - mom(Q, k) for k in range(3)]
import sympy as sp
sol = sp.Matrix(M).LUsolve(sp.Matrix(rhs))
for a, s in enumerate(sup): Q[s] += F(str(sol[a]))
assert all(v >= 0 for v in Q) and all(v >= 0 for v in P)
assert mom(Q, 0) == 1 and mom(Q, 1) == mom(P, 1) and mom(Q, 2) == mom(P, 2)
print("X =", [str(v) for v in P]); print("Y =", [str(v) for v in Q])
print("E X^3 =", mom(P, 3), " E Y^3 =", mom(Q, 3), " (E Y^3 > E X^3:", mom(Q, 3) > mom(P, 3), ")")

def bern_nonneg(coef_fn, a, b, depth=0):
    """coef_fn(s) da los coeficientes (monomios en u) de un polinomio de grado <=3 en t = a + (b-a) u, u in [0,1].
    Devuelve True si se prueba >= 0 en [a,b] por Bernstein con subdivisión."""
    c = coef_fn(a, b)
    bern = [sum(F(comb(k, i), comb(3, i)) * c[i] for i in range(k + 1)) for k in range(4)]
    if all(x >= 0 for x in bern): return True
    if bern[0] < 0 or bern[3] < 0 or depth > 30: return False
    m = (a + b) / 2
    return bern_nonneg(coef_fn, a, m, depth + 1) and bern_nonneg(coef_fn, m, b, depth + 1)

def poly_shift(terms, a, b):
    # terms: lista de (coef, x0, k) para coef*(x0 - t)^k con t = a + (b-a)u  -> monomios en u (grado 3)
    out = [F(0)] * 4
    h = b - a
    for c, x0, k in terms:
        # (x0 - a - h u)^k
        A = x0 - a
        for i in range(k + 1):
            out[i] += c * comb(k, i) * A ** (k - i) * (-h) ** i
    return out

# 2. X <=_{4-wcx} Y exacto
ok = True
for j in range(N):
    terms = [(Q[x] - P[x], F(x), 3) for x in range(j + 1, N + 1)]
    ok &= bern_nonneg(lambda a, b: poly_shift(terms, a, b), F(j), F(j + 1))
print("d(t) >= 0 en [0,%d] (Bernstein exacto):" % N, ok)

# 3. dual LP (float), grilla de t con paso 1/KT, z con paso 1/KZ
KT, KZ = 4, 256
tg = np.arange(0, N * KT + 1) / KT; zg = np.linspace(0, N, N * KZ + 1)
pf = np.array([float(v) for v in P]); qf = np.array([float(v) for v in Q])
mY = np.array([qf @ xs ** k for k in range(4)])
A_t = sl(xs, tg, 2) @ pf; B_t = sl(xs, tg, 3) @ qf
nT = len(tg)
# variables: lambda(4, libres), mu(nT), nu(nT)
Zp = np.vstack([zg ** k for k in range(4)]).T
rows = np.hstack([Zp, sl(zg, tg, 2).T * 0 + np.maximum(zg[:, None] - tg[None, :], 0) ** 2, -np.maximum(zg[:, None] - tg[None, :], 0) ** 3])
c = -np.concatenate([mY, A_t, -B_t])
A_eq = np.concatenate([np.zeros(4), np.ones(2 * nT)])[None, :]
bounds = [(None, None)] * 4 + [(0, None)] * (2 * nT)
r = linprog(c, A_ub=rows, b_ub=np.zeros(len(zg)), A_eq=A_eq, b_eq=[1], bounds=bounds, method="highs")
print("dual LP: status", r.status, " valor optimo =", -r.fun)
sol = r.x
lam = [F(v).limit_denominator(10 ** 7) for v in sol[:4]]
mu = {F(int(round(t * KT)), KT): F(max(v, 0)).limit_denominator(10 ** 7) for t, v in zip(tg, sol[4:4 + nT]) if v > 1e-12}
nu = {F(int(round(t * KT)), KT): F(max(v, 0)).limit_denominator(10 ** 7) for t, v in zip(tg, sol[4 + nT:]) if v > 1e-12}
# pequeño margen: restar delta a lambda_0 para que psi <= 0 sea estricto
delta = F(1, 10 ** 6)
lam[0] -= delta
def psi_terms(a):
    # psi(z) en [a, ...]: polinomio + sum_{t<=a} mu (z-t)^2 - nu (z-t)^3  (válido en un intervalo sin nodos interiores)
    return lam, [(m, t, 2) for t, m in mu.items() if t <= a] + [(-n, t, 3) for t, n in nu.items() if t <= a]
knots = sorted(set([F(0), F(N)] + list(mu) + list(nu)))
knots = [k for k in knots if 0 <= k <= N]
def coef_neg_psi(a, b):
    l, tt = psi_terms(a)
    h = b - a
    out = [F(0)] * 4
    for k in range(4):            # -lambda_k z^k, z = a + h u
        for i in range(k + 1): out[i] -= l[k] * comb(k, i) * a ** (k - i) * h ** i
    for cc, t, k in tt:           # -cc (z - t)^k
        A = a - t
        for i in range(k + 1): out[i] -= cc * comb(k, i) * A ** (k - i) * h ** i
    return out
okpsi = all(bern_nonneg(coef_neg_psi, knots[i], knots[i + 1]) for i in range(len(knots) - 1))
def EY(k): return mom(Q, k)
val = sum(lam[k] * EY(k) for k in range(4)) \
    + sum(m * sum(P[x] * max(F(x) - t, 0) ** 2 for x in range(N + 1)) for t, m in mu.items()) \
    - sum(n * sum(Q[x] * max(F(x) - t, 0) ** 3 for x in range(N + 1)) for t, n in nu.items())
print("psi <= 0 en [0,%d] (Bernstein exacto):" % N, okpsi, "  valor del certificado =", float(val), ">0:", val > 0)
json.dump({"X": [str(v) for v in P], "Y": [str(v) for v in Q], "lam": [str(v) for v in lam],
           "mu": {str(k): str(v) for k, v in mu.items()}, "nu": {str(k): str(v) for k, v in nu.items()},
           "val": str(val), "psi_ok": okpsi, "orden_ok": ok}, open('exp03_certificado_%d.json' % it_obj, 'w'), indent=1)
