"""exp16: certificado dual con k-tuplas iguales para la cota superior de sup_NWU (conjetura C1).

Superaditividad iterada: g(k s) >= k g(s). Con g >= 0 no decreciente, g(0)=0, el par (V, nu) certifica
N(g) <= V M(g) si, para todo t > 0,
    C(t) = V e^{-t} - W(t) + Phi(t) >= 0,   Phi(t) = sum_{(k,s)} nu_{k,s} [ (k-1) 1{t <= s} - 1{s < t <= k s} ]
(cada k-tupla de s aporta #{piezas >= t} - 1{k s >= t}). Phi es constante entre los quiebres {s, k s};
D(t) = W(t) - V e^{-t} es monótona en (0,a], [a,b] y [b,inf) para V fijo, así que basta exigir
Phi >= D en los dos extremos de cada intervalo (exacto, sin discretizar t).
Las tuplas: s = a + u, u en una grilla de [0, umax], k = 2..K.
"""
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

def resolver(al, be, U, K, umax_frac=1.0):
    a, b = -np.log(1 - al), -np.log(1 - be)
    q, r = 1 - al, 1 - be
    umax = umax_frac * (b - a)
    us = np.linspace(0, umax, U + 1)
    vars_ = [(k, a + u) for k in range(2, K + 1) for u in us]
    pts = sorted(set([a, b] + [s for _, s in vars_] + [k * s for k, s in vars_]))
    pts = np.array(pts)
    P = len(pts)
    # intervalo l = (pts[l-1], pts[l]] con pts[-1] := 0; l = 0..P-1, más el intervalo final (pts[P-1], inf): Phi = 0 ahí
    idx = {p: i for i, p in enumerate(pts)}
    def W(t):
        return np.clip((np.exp(-np.clip(t, a, None)) - r) / (q - r), 0, None) if t < b else 0.0
    # variables: V, nu (nv), Phi_l (P)
    nv = len(vars_)
    nV = 1 + nv + P
    rows, cols, vals = [], [], []
    beq = []
    r_ = 0
    # Phi_0 = sum (k-1) nu ; Phi_l = Phi_{l-1} + saltos en pts[l-1] (frontera entre intervalo l-1 y l)
    salto = [[] for _ in range(P)]  # salto[i]: lista (var, valor) en el punto pts[i]
    for j, (k, s) in enumerate(vars_):
        salto[idx[s]].append((j, -k))
        salto[idx[k * s]].append((j, +1))
    rows.append(r_); cols.append(1 + nv + 0); vals.append(1.0)
    for j, (k, s) in enumerate(vars_):
        rows.append(r_); cols.append(1 + j); vals.append(-(k - 1))
    beq.append(0.0); r_ += 1
    for l in range(1, P):
        rows += [r_, r_]; cols += [1 + nv + l, 1 + nv + l - 1]; vals += [1.0, -1.0]
        for j, v in salto[l - 1]:
            rows.append(r_); cols.append(1 + j); vals.append(-v)
        beq.append(0.0); r_ += 1
    Aeq = coo_matrix((vals, (rows, cols)), shape=(r_, nV)).tocsr()
    # desigualdades: Phi_l >= W(t) - V e^{-t} en t = extremos del intervalo l:  -Phi_l - V e^{-t} <= -W(t)
    rows, cols, vals, bub = [], [], [], []
    r_ = 0
    izq = np.r_[1e-12, pts[:-1]]
    for l in range(P):
        for t in (izq[l], pts[l]):
            rows += [r_, r_]; cols += [1 + nv + l, 0]; vals += [-1.0, -np.exp(-t)]
            bub.append(-W(t)); r_ += 1
    # intervalo final (pts[-1], inf): Phi = 0 >= -V e^{-t}: siempre vale.
    # además, a la derecha de cada quiebre el valor límite usa el mismo Phi_l+1 (cubierto por izq[l+1]).
    Aub = coo_matrix((vals, (rows, cols)), shape=(r_, nV)).tocsr()
    c = np.zeros(nV); c[0] = 1.0
    bounds = [(0, None)] * (1 + nv) + [(None, None)] * P
    res = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=bounds, method="highs")
    return res, vars_, a, b

if __name__ == "__main__":
    al, be = float(sys.argv[1]), float(sys.argv[2])
    U, K = int(sys.argv[3]), int(sys.argv[4])
    res, vars_, a, b = resolver(al, be, U, K)
    q = 1 - al
    print(f"(alpha,beta)=({al},{be}) b/a={b/a:.4f}: status={res.status} V={res.fun:.9f}  alpha/(1-alpha)={al/(1-al):.9f}")
    nu = res.x[1:1 + len(vars_)]
    tot = {}
    for (k, s), x in zip(vars_, nu):
        if x > 1e-12:
            tot.setdefault(k, []).append((round((s - a) / (b - a), 4), x))
    for k in sorted(tot)[:8]:
        m = sum(x for _, x in tot[k])
        print(f"  k={k}: masa {m:.6g} (geom (1-q)^2 q^(k-1) = {(1-q)**2*q**(k-1):.6g}); u/(b-a) con masa: {[(u, round(x, 7)) for u, x in tot[k][:6]]}")
