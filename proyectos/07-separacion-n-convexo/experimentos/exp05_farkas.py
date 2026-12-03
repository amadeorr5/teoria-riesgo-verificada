"""exp05 — Certificado de Farkas EXACTO de que no existe Z (n = 4) para un par (X, Y) de exp04.

Busca (LP dual, float) lambda_0..3 libres, mu_t, nu_t >= 0 en la grilla t = j/KT, con
   psi(z) = sum_k lambda_k z^k + sum_t mu_t (z-t)_+^2 - sum_t nu_t (z-t)_+^3 <= 0 para z en la grilla fina,
maximizando val = sum_k lambda_k E Y^k + sum mu_t E(X-t)_+^2 - sum nu_t E(Y-t)_+^3 (normalización sum mu + sum nu = 1).
Después redondea a racionales, baja lambda_0 en delta y VERIFICA EXACTO:
   psi <= 0 en [min Y, max Y] (Bernstein con subdivisión entre nodos) y val > 0.
Uso: exp05_farkas.py archivo.json indice KT
"""
import numpy as np, sys, json
from fractions import Fraction as F
from math import comb
from scipy.optimize import linprog
arch, idx, KT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
d = json.load(open(arch))[idx]
P = [F(v) for v in d["X"]]; Q = [F(v) for v in d["Y"]]; N = len(P) - 1
xs = np.arange(N + 1.0); p = np.array([float(v) for v in P]); q = np.array([float(v) for v in Q])
lo = min(i for i in range(N + 1) if Q[i] > 0); hi = max(i for i in range(N + 1) if Q[i] > 0)
def mom(R, k): return sum(R[i] * F(i) ** k for i in range(N + 1))
tg = np.arange(0, N * KT + 1) / KT; nT = len(tg)
zg = np.linspace(lo, hi, (hi - lo) * 512 + 1)
mY = np.array([q @ xs ** k for k in range(4)])
A_t = (np.maximum(xs[None, :] - tg[:, None], 0) ** 2) @ p
B_t = (np.maximum(xs[None, :] - tg[:, None], 0) ** 3) @ q
D2 = np.maximum(zg[:, None] - tg[None, :], 0)
rows = np.hstack([np.vstack([zg ** k for k in range(4)]).T, D2 ** 2, -D2 ** 3])
c = -np.concatenate([mY, A_t, -B_t])
r = linprog(c, A_ub=rows, b_ub=np.zeros(len(zg)), A_eq=np.concatenate([np.zeros(4), np.ones(2 * nT)])[None, :], b_eq=[1],
            bounds=[(None, None)] * 4 + [(0, None)] * (2 * nT), method="highs")
print("LP dual: status", r.status, " val =", -r.fun)
s = r.x
lam = [F(v).limit_denominator(10 ** 8) for v in s[:4]]
mu = {F(i, KT): F(v).limit_denominator(10 ** 8) for i, v in enumerate(s[4:4 + nT]) if v > 1e-10}
nu = {F(i, KT): F(v).limit_denominator(10 ** 8) for i, v in enumerate(s[4 + nT:]) if v > 1e-10}
def val_cert(lam):
    return sum(lam[k] * mom(Q, k) for k in range(4)) \
        + sum(m * sum(P[x] * max(F(x) - t, 0) ** 2 for x in range(N + 1)) for t, m in mu.items()) \
        - sum(n * sum(Q[x] * max(F(x) - t, 0) ** 3 for x in range(N + 1)) for t, n in nu.items())
def bern_ok(fc, a, b, dep=0):
    c = fc(a, b); bern = [sum(F(comb(k, i), comb(3, i)) * c[i] for i in range(k + 1)) for k in range(4)]
    if all(x >= 0 for x in bern): return True
    if bern[0] < 0 or bern[3] < 0 or dep > 40: return False
    m = (a + b) / 2
    return bern_ok(fc, a, m, dep + 1) and bern_ok(fc, m, b, dep + 1)
def negpsi(lam):
    def fc(a, b):
        h = b - a; out = [F(0)] * 4
        for k in range(4):
            for i in range(k + 1): out[i] -= lam[k] * comb(k, i) * a ** (k - i) * h ** i
        for t, m in mu.items():
            if t <= a:
                for i in range(3): out[i] -= m * comb(2, i) * (a - t) ** (2 - i) * h ** i
        for t, n in nu.items():
            if t <= a:
                for i in range(4): out[i] += n * comb(3, i) * (a - t) ** (3 - i) * h ** i
        return out
    return fc
knots = sorted(set([F(lo), F(hi)] + [t for t in list(mu) + list(nu) if lo < t < hi]))
v0 = val_cert(lam)
print("val (racional, antes de delta) =", float(v0))
# buscar el menor delta (potencia de 2 de v0) con psi <= 0
for e in range(1, 40):
    delta = v0 / 2 ** e if v0 > 0 else None
    if delta is None: break
for e in range(1, 30):
    if v0 <= 0: break
    delta = v0 * (1 - F(1, 2 ** e))
    lam2 = [lam[0] - delta] + lam[1:]
    if all(bern_ok(negpsi(lam2), knots[i], knots[i + 1]) for i in range(len(knots) - 1)):
        v = val_cert(lam2)
        print("CERTIFICADO EXACTO: psi <= 0 en [%d,%d] y val = %s = %.3e > 0" % (lo, hi, v, float(v)))
        json.dump({"X": d["X"], "Y": d["Y"], "lam": [str(x) for x in lam2], "mu": {str(k): str(v_) for k, v_ in mu.items()},
                   "nu": {str(k): str(v_) for k, v_ in nu.items()}, "val": str(v), "soporte_Z": [lo, hi]},
                  open("exp05_certificado.json", "w"), indent=1)
        break
    if e == 29: print("no se pudo certificar")
