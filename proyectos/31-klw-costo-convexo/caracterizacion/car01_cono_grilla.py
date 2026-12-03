"""car01: n=3 (o n general), k fijo. Cono K_m de las f convexas en la grilla (kinks d_j = Δ²f(j) >= 0) tales que, para TODA F
n-CM con soporte en {0..m-1} (y todo c entero), alguna JM es óptima.
Para n=3, k=2 toda JM da la misma ley de pares, y la condición es: para todo par (w, v) de acoplamientos intercambiables con la
misma marginal, v JM de suma c: E_w c_k >= E_v c_k. Por dualidad de LP eso equivale a que exista phi_c con
  a_o(d) >= phi_c . marg(o)   para toda órbita o,     a_j(d) <= phi_c . marg(j)   para toda órbita JM j (suma c).
Para n >= 4 las JM no dan todas el mismo valor y esta condición (todas las JM óptimas) es más fuerte que lo pedido; se usa sólo n=3.
Se maximiza d_s - d_t (con sum d = 1) para ver qué igualdades fuerza K_m."""
import itertools, sys
from math import comb
import numpy as np
from scipy.optimize import linprog
n, k, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
orbs = list(itertools.combinations_with_replacement(range(m), n))
S = k * (m - 1)                 # sumas de k coordenadas en {0..S}; kinks en 1..S-1
J = list(range(1, S))
def a_vec(o):                   # E_o c_k como función lineal de d: coef de d_j = promedio de (s - j)_+
    r = np.zeros(len(J))
    Ks = list(itertools.combinations(range(n), k))
    for K in Ks:
        s = sum(o[i] for i in K)
        for t, j in enumerate(J): r[t] += max(0, s - j)
    return r / len(Ks)
A = {o: a_vec(o) for o in orbs}
marg = {o: np.array([o.count(x) / n for x in range(m)]) for o in orbs}
cs = sorted({sum(o) for o in orbs})
# variables: d (len J), phi_c (m por cada c con JM)
cs = [c for c in cs if any(sum(o) == c for o in orbs)]
nd = len(J); nv = nd + m * len(cs)
def resolver(obj):
    A_ub, b_ub = [], []
    for ci, c in enumerate(cs):
        off = nd + m * ci
        for o in orbs:
            row = np.zeros(nv); row[:nd] = -A[o]; row[off:off + m] = marg[o]; A_ub.append(row); b_ub.append(0)   # phi.marg - a <= 0
            if sum(o) == c:
                row = np.zeros(nv); row[:nd] = A[o]; row[off:off + m] = -marg[o]; A_ub.append(row); b_ub.append(0)  # a - phi.marg <= 0
    A_eq = [np.concatenate([np.ones(nd), np.zeros(nv - nd)])]
    bounds = [(0, None)] * nd + [(None, None)] * (nv - nd)
    r = linprog(-obj, A_ub=np.array(A_ub), b_ub=b_ub, A_eq=A_eq, b_eq=[1], bounds=bounds, method='highs')
    return (-r.fun, r.x[:nd]) if r.status == 0 else (None, None)
print(f"n={n} k={k} m={m}: kinks {J}, c en {cs}")
pares = [(a, b) for a in range(len(J)) for b in range(len(J)) if a != b]
if len(sys.argv) > 4: pares = [(J.index(int(x.split(',')[0])), J.index(int(x.split(',')[1]))) for x in sys.argv[4:]]
for s_, t_ in pares:
    obj = np.zeros(nv); obj[s_] = 1; obj[t_] = -1
    val, d = resolver(obj)
    print(f"  max d_{J[s_]} - d_{J[t_]} = {val:.6f}   d={np.round(d, 4).tolist()}" if val is not None else "  infactible", flush=True)
