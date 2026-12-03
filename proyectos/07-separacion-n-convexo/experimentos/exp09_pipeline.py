"""exp09 — Tubería completa para n general: par EXACTO + filtro LP de Z + certificado de Farkas GLOBAL exacto.

Uso: python exp09_pipeline.py n seed N DEN TR KT [modo] [LB]
  modo '' : X libre en {0..N};   modo 'hull': X en {1..N-1}, Y >= LB en 0 y en N  (supp X ⊂ [min Y, max Y]).
Par: X racional (denominador DEN). Y = vértice exacto de
  {Y pmf: momentos 1..n-2 = X, Bernstein grado n-1 de d(t)=E(Y-t)_+^{n-1}-E(X-t)_+^{n-1} >= 0 en cada [j,j+1],
   E Y^{n-1} >= E X^{n-1} + GAP, cotas inferiores}.
  (Bernstein >= 0 en [j,j+1] para j=0..N-1; para t<=0, d(t)=E Y^{n-1}-E X^{n-1} >= GAP; para t>=N, d=0.)
Certificado: Psi(z) = sum_k lam_k z^k + sum_t mu_t (z-t)_+^{n-2} - sum_t nu_t (z-t)_+^{n-1}, mu,nu >= 0, t en la grilla
  {-L..N} paso 1/KT. Si Psi <= 0 en todo R y val = sum lam_k E Y^k + sum mu_t E(X-t)_+^{n-2} - sum nu_t E(Y-t)_+^{n-1} > 0,
  no existe Z con X <=_{(n-1)-cx} Z <=_{n-cx} Y  (E Psi(Z) >= val > 0 >= E Psi(Z)).
  Verificación EXACTA: Bernstein con subdivisión entre nodos; colas z = a - s y z = b + s con coeficientes en s <= 0.
Guarda los certificados en exp09_cert_n{n}_{modo}_s{seed}.json
"""
import numpy as np, sys, json, os
from fractions import Fraction as F
from math import comb
import sympy as sp
from scipy.optimize import linprog
n, seed, N, DEN, TR, KT = [int(a) for a in sys.argv[1:7]]
modo = sys.argv[7] if len(sys.argv) > 7 else ""
LB = F(sys.argv[8]) if len(sys.argv) > 8 else F(1, 50)
d = n - 1; GAP = F(1, 100)
L = N if n % 2 == 1 else 1
rng = np.random.default_rng(seed)
xs = np.arange(N + 1.0)
def sl(p, t, k): return np.maximum(p[None, :] - t[:, None], 0) ** k
def bern_rows_exact():
    rows = []
    for j in range(N):
        for kk in range(d + 1):
            r = [F(0)] * (N + 1)
            for x in range(j + 1, N + 1):
                a = x - j; c = [comb(d, i) * F(a) ** (d - i) * (-1) ** i for i in range(d + 1)]
                r[x] = sum(F(comb(kk, i), comb(d, i)) * c[i] for i in range(kk + 1))
            rows.append(r)
    return rows
BRx = bern_rows_exact(); BR = np.array([[float(v) for v in r] for r in BRx])
lbx = [F(0)] * (N + 1)
if modo == "hull": lbx[0] = lbx[N] = LB
def mom(R, k): return sum(R[i] * F(i) ** k for i in range(N + 1))
def vertice(P):
    p = np.array([float(v) for v in P])
    A_eq = np.vstack([xs ** k for k in range(n - 1)]); b_eq = A_eq @ p
    A_ub = np.vstack([-BR, -(xs ** d)[None, :]]); b_ub = np.concatenate([-(BR @ p), [-(p @ xs ** d) - float(GAP)]])
    r = linprog(rng.normal(size=N + 1), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                bounds=[(float(v), None) for v in lbx], method="highs")
    if r.status != 0: return None
    q = r.x
    filas, lado = [], []
    for k in range(n - 1):
        filas.append([F(i) ** k for i in range(N + 1)]); lado.append(mom(P, k))
    slack = A_ub @ q - b_ub
    for idx in np.argsort(np.abs(slack)):
        if abs(slack[idx]) > 1e-9: break
        if idx < len(BRx): filas.append(BRx[idx]); lado.append(sum(BRx[idx][i] * P[i] for i in range(N + 1)))
        else: filas.append([F(i) ** d for i in range(N + 1)]); lado.append(mom(P, d) + GAP)
    for i in range(N + 1):
        if q[i] - float(lbx[i]) < 1e-10:
            e = [F(0)] * (N + 1); e[i] = F(1); filas.append(e); lado.append(lbx[i])
    M = sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in f] for f in filas])
    b = sp.Matrix([sp.Rational(v.numerator, v.denominator) for v in lado])
    if M.rank() < N + 1: return None
    sel = []; cur = sp.zeros(0, N + 1)
    for i in range(M.rows):
        cand = cur.col_join(M[i, :])
        if cand.rank() > cur.rows: cur = cand; sel.append(i)
        if len(sel) == N + 1: break
    sol = M.extract(sel, list(range(N + 1))).LUsolve(b.extract(sel, [0]))
    Q = [F(int(sp.fraction(v)[0]), int(sp.fraction(v)[1])) for v in sol]
    if any(Q[i] < lbx[i] for i in range(N + 1)): return None
    for k in range(n - 1):
        if mom(Q, k) != mom(P, k): return None
    for r_ in BRx:
        if sum(r_[i] * (Q[i] - P[i]) for i in range(N + 1)) < 0: return None
    if mom(Q, d) - mom(P, d) < GAP: return None
    return Q
def Z_infactible(P, Q, K):
    p = np.array([float(v) for v in P]); q = np.array([float(v) for v in Q])
    zs = np.arange(-L * K, N * K + 1) / K; tg = zs
    A_eq = np.vstack([zs ** k for k in range(n)]); b_eq = np.array([q @ xs ** k for k in range(n)])
    A_ub = np.vstack([-sl(zs, tg, d - 1), sl(zs, tg, d)]); b_ub = np.concatenate([-(sl(xs, tg, d - 1) @ p), sl(xs, tg, d) @ q])
    r = linprog(np.zeros(len(zs)), A_ub=A_ub, b_ub=b_ub + 1e-9, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    return r.status != 0
# ---------- certificado ----------
def poly_coefs(lam, mu, nu, a, h):
    """coeficientes en u de Psi(a + h u) suponiendo que en el tramo todos los nodos t <= a están 'activos'
    y ninguno con t > a (válido si el tramo no contiene nodos en su interior y h puede ser negativo para colas izq.)"""
    out = [F(0)] * (d + 1)
    for k in range(d + 1):
        for i in range(k + 1): out[i] += lam[k] * comb(k, i) * a ** (k - i) * h ** i
    for t, m in mu.items():
        if t <= a and h > 0:
            for i in range(d - 1 + 1): out[i] += m * comb(d - 1, i) * (a - t) ** (d - 1 - i) * h ** i
    for t, v in nu.items():
        if t <= a and h > 0:
            for i in range(d + 1): out[i] -= v * comb(d, i) * (a - t) ** (d - i) * h ** i
    return out
def bern_le0(fc, a, b, dep=0):
    c = fc(a, b - a); bern = [sum(F(comb(k, i), comb(d, i)) * c[i] for i in range(k + 1)) for k in range(d + 1)]
    if all(x <= 0 for x in bern): return True, 1
    if bern[0] > 0 or bern[d] > 0 or dep > 30: return False, 0
    m = (a + b) / 2
    o1, c1 = bern_le0(fc, a, m, dep + 1)
    if not o1: return False, 0
    o2, c2 = bern_le0(fc, m, b, dep + 1)
    return o2, c1 + c2
def verificar(P, Q, lam, mu, nu):
    knots = sorted(set(list(mu) + list(nu)) | {F(-L), F(N)})
    fc = lambda a, h: poly_coefs(lam, mu, nu, a, h)
    nsub = 0
    for a, b in zip(knots, knots[1:]):
        o, c = bern_le0(fc, a, b)
        if not o: return False, None
        nsub += c
    if any(x > 0 for x in poly_coefs(lam, mu, nu, knots[0], F(-1))): return False, None   # z = a - s
    if any(x > 0 for x in poly_coefs(lam, mu, nu, knots[-1], F(1))): return False, None   # z = b + s
    val = sum(lam[k] * mom(Q, k) for k in range(d + 1)) \
        + sum(m * sum(P[x] * max(F(x) - t, 0) ** (d - 1) for x in range(N + 1)) for t, m in mu.items()) \
        - sum(v * sum(Q[x] * max(F(x) - t, 0) ** d for x in range(N + 1)) for t, v in nu.items())
    return val > 0, (val, nsub)
def certificado(P, Q):
    p = np.array([float(v) for v in P]); q = np.array([float(v) for v in Q])
    tg = np.arange(-L * KT, N * KT + 1) / KT; nT = len(tg)
    zg = np.linspace(-L, N, (N + L) * KT * 16 + 1)
    mY = np.array([q @ xs ** k for k in range(n)])
    A_t = sl(xs, tg, d - 1) @ p; B_t = sl(xs, tg, d) @ q
    D = np.maximum(zg[:, None] - tg[None, :], 0)
    rows = [np.hstack([np.vstack([zg ** k for k in range(n)]).T, D ** (d - 1), -D ** d])]
    # cola izquierda z = -L - s: coeficientes en s de sum lam_k (-L - s)^k  <= 0
    a = -L
    for i in range(n):
        r = np.zeros(n + 2 * nT)
        for k in range(i, n): r[k] = comb(k, i) * a ** (k - i) * (-1) ** i
        rows.append(r[None, :])
    # cola derecha z = N + s
    a = N
    for i in range(n):
        r = np.zeros(n + 2 * nT)
        for k in range(i, n): r[k] = comb(k, i) * a ** (k - i)
        if i <= d - 1: r[n:n + nT] = comb(d - 1, i) * (a - tg) ** (d - 1 - i)
        r[n + nT:] = -comb(d, i) * (a - tg) ** (d - i)
        rows.append(r[None, :])
    A = np.vstack(rows)
    c = -np.concatenate([mY, A_t, -B_t])
    r = linprog(c, A_ub=A, b_ub=np.zeros(A.shape[0]), A_eq=np.concatenate([np.zeros(n), np.ones(2 * nT)])[None, :], b_eq=[1],
                bounds=[(-1e4, 1e4)] * n + [(0, None)] * (2 * nT), method="highs")
    if r.status != 0 or -r.fun <= 1e-9: return None
    s = r.x
    for D_ in [10 ** 4, 10 ** 5, 10 ** 6, 10 ** 8]:
        lam = [F(v).limit_denominator(D_) for v in s[:n]]
        mu = {F(i - L * KT, KT): F(v).limit_denominator(D_) for i, v in enumerate(s[n:n + nT]) if v > 1e-9}
        nu = {F(i - L * KT, KT): F(v).limit_denominator(D_) for i, v in enumerate(s[n + nT:]) if v > 1e-9}
        mu = {k: v for k, v in mu.items() if v > 0}; nu = {k: v for k, v in nu.items() if v > 0}
        for frac in [F(1, 2), F(3, 4), F(1, 4), F(7, 8), F(1, 8)]:
            lam2 = [lam[0] - F(-r.fun).limit_denominator(D_) * frac] + lam[1:]
            ok, info = verificar(P, Q, lam2, mu, nu)
            if ok: return lam2, mu, nu, info
    return "LPok"
out = []; nv = 0
for it in range(TR):
    w = rng.dirichlet(np.ones(N + 1) * float(os.environ.get("ALPHA", "0.5")))
    if modo == "hull": w[0] = w[N] = 0; w /= w.sum()
    P = [F(int(round(v * DEN)), DEN) for v in w]
    j = max(range(N + 1), key=lambda i: P[i]); P[j] += 1 - sum(P)
    if min(P) < 0: continue
    Q = vertice(P)
    if Q is None: continue
    nv += 1
    if not (Z_infactible(P, Q, 8) and Z_infactible(P, Q, 16)): continue
    c = certificado(P, Q)
    if c is None or c == "LPok":
        print("candidato it=%d sin certificado (%s)" % (it, c)); continue
    lam, mu, nu, (val, nsub) = c
    print("CERTIFICADO it=%d val=%.3e subint=%d  X=%s  Y=%s" % (it, float(val), nsub, [str(v) for v in P], [str(v) for v in Q]))
    out.append({"n": n, "X": [str(v) for v in P], "Y": [str(v) for v in Q], "lam": [str(v) for v in lam],
                "mu": {str(k): str(v) for k, v in mu.items()}, "nu": {str(k): str(v) for k, v in nu.items()}, "val": str(val)})
print("n=%d N=%d modo=%s pares=%d certificados=%d" % (n, N, modo, nv, len(out)))
json.dump(out, open("exp09_cert_n%d_%s_s%d.json" % (n, modo or "libre", seed), "w"), indent=1)
