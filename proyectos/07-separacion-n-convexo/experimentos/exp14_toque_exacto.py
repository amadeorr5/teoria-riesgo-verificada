"""exp14 — n = 5 (d = 4): par EXACTO con toque en la frontera.
X: átomos en x1 = 0 y en t0 (ninguno en (0, t0)), resto en (t0, N/S]. Y: vértice exacto de
  {Y pmf en la grilla {0..N}/S : momentos 1..d-1 = X, D(t0) = 0, Bernstein grado d de D >= 0 en cada celda, E Y^d >= E X^d + GAP}.
Si existe, por el Lema 5' (P_X en (-inf,t0] = p1 δ_0 + p2 δ_{t0} es determinada por sus momentos 0..3 en (-inf,t0],
vía Q(u) = u (u - t0)^2 >= 0 con u = t0 - z) no existe Z: CONTRAEJEMPLO con n = 5.
Uso: python exp14_toque_exacto.py N S T0 seed TR"""
import numpy as np, sys, json
from fractions import Fraction as F
from math import comb
import sympy as sp
from scipy.optimize import linprog
N, S, T0, seed, TR = [int(a) for a in sys.argv[1:6]]
n = int(sys.argv[6]) if len(sys.argv) > 6 else 5
d = n - 1; GAP = F(1, 1000); rng = np.random.default_rng(seed)
xs = [F(i, S) for i in range(N + 1)]; xf = np.array([float(v) for v in xs]); t0 = F(T0, S)
def rows_bern():
    R = []
    for j in range(N):
        a, h = F(j, S), F(1, S)
        for k in range(d + 1):
            r = [F(0)] * (N + 1)
            for i, x in enumerate(xs):
                if x > a:
                    c = [comb(d, l) * (x - a) ** (d - l) * (-h) ** l for l in range(d + 1)]
                    r[i] = sum(F(comb(k, l), comb(d, l)) * c[l] for l in range(k + 1))
            R.append(r)
    return R
BR = rows_bern(); BRf = np.array([[float(v) for v in r] for r in BR])
rowt0 = [max(x - t0, 0) ** d for x in xs]
mom = lambda R, k: sum(R[i] * xs[i] ** k for i in range(N + 1))
def vertice(P):
    p = np.array([float(v) for v in P])
    Aeq = [[float(x ** k) for x in xs] for k in range(d)] + [[float(v) for v in rowt0]]
    beq = [float(mom(P, k)) for k in range(d)] + [float(sum(rowt0[i] * P[i] for i in range(N + 1)))]
    Aub = np.vstack([-BRf, -np.array([float(x ** d) for x in xs])[None, :]])
    bub = np.concatenate([-(BRf @ p), [-float(mom(P, d) + GAP)]])
    r = linprog(rng.normal(size=N + 1), A_ub=Aub, b_ub=bub, A_eq=np.array(Aeq), b_eq=beq, bounds=(0, None), method="highs")
    if r.status != 0: return None
    q = r.x; filas, lado = [], []
    for k in range(d): filas.append([x ** k for x in xs]); lado.append(mom(P, k))
    filas.append(rowt0); lado.append(sum(rowt0[i] * P[i] for i in range(N + 1)))
    sl_ = Aub @ q - bub
    for idx in np.argsort(np.abs(sl_)):
        if abs(sl_[idx]) > 1e-9: break
        if idx < len(BR): filas.append(BR[idx]); lado.append(sum(BR[idx][i] * P[i] for i in range(N + 1)))
        else: filas.append([x ** d for x in xs]); lado.append(mom(P, d) + GAP)
    for i in range(N + 1):
        if q[i] < 1e-10:
            e = [F(0)] * (N + 1); e[i] = F(1); filas.append(e); lado.append(F(0))
    M = sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in f] for f in filas])
    b = sp.Matrix([sp.Rational(v.numerator, v.denominator) for v in lado])
    if M.rank() < N + 1: return None
    sel = []; cur = sp.zeros(0, N + 1)
    for i in range(M.rows):
        c = cur.col_join(M[i, :])
        if c.rank() > cur.rows: cur = c; sel.append(i)
        if len(sel) == N + 1: break
    sol = M.extract(sel, list(range(N + 1))).LUsolve(b.extract(sel, [0]))
    Q = [F(int(sp.fraction(v)[0]), int(sp.fraction(v)[1])) for v in sol]
    if min(Q) < 0: return None
    if any(mom(Q, k) != mom(P, k) for k in range(d)): return None
    if sum(rowt0[i] * (Q[i] - P[i]) for i in range(N + 1)) != 0: return None
    if any(sum(r_[i] * (Q[i] - P[i]) for i in range(N + 1)) < 0 for r_ in BR): return None
    if mom(Q, d) - mom(P, d) < GAP: return None
    return Q
out = []
for it in range(TR):
    idx = [0, T0] + list(range(T0 + 1, N + 1))
    w = np.zeros(N + 1); w[idx] = rng.dirichlet(np.ones(len(idx)) * 0.5); w[0] = max(w[0], .05); w[T0] = max(w[T0], .05); w /= w.sum()
    P = [F(int(round(v * 200)), 200) for v in w]; j = int(np.argmax(w)); P[j] += 1 - sum(P)
    if min(P) < 0: continue
    Q = vertice(P)
    if Q is None: continue
    Delta = mom(Q, d) - mom(P, d)
    print("PAR EXACTO it=%d  Delta=%s  X=%s  Y=%s" % (it, Delta, {str(xs[i]): str(P[i]) for i in range(N + 1) if P[i]}, {str(xs[i]): str(Q[i]) for i in range(N + 1) if Q[i]}))
    out.append({"n": n, "S": S, "t0": str(t0), "X": [str(v) for v in P], "Y": [str(v) for v in Q]})
    if len(out) >= 3: break
json.dump(out, open("exp14_pares_n%d_N%d_S%d_T%d.json" % (n, N, S, T0), "w"), indent=1)
print("pares exactos:", len(out))
