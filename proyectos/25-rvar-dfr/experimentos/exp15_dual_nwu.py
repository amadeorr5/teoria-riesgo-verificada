"""exp15: certificados duales (cotas SUPERIORES rigurosas) para sup_NWU RVaR con media 1.

Para g >= 0 no decreciente con g(0)=0 (mezcla de indicadoras 1{y>=t} o 1{y>t}), el funcional lineal
int g c >= 0 para toda g así si y sólo si C(t) := int_t^inf c >= 0 para todo t > 0.
Con c = V e^{-y} - w(y) - sum_pares nu(y1,y2)[delta_{y1+y2} - delta_{y1} - delta_{y2}] (superaditividad,
nu >= 0), C(t) = V e^{-t} - W(t) + Phi(t), donde cada par (m <= M) aporta +1 en (0,m], -1 en (M, m+M]
(o los intervalos semiabiertos al revés, según la convención). Si C >= 0, entonces
N(g) <= V M(g) para toda g superaditiva no decreciente, o sea sup_NWU RVaR <= V.
Discretización conservadora: pares en la grilla h; Phi es constante en cada celda (lh,(l+1)h];
se exige Phi_l >= W(lh) - V e^{-(l+1)h} >= sup de W - V e^{-t} en la celda cerrada.
W(t) = int_t^inf w, w = e^{-y} 1[a,b) / (beta - alpha).
"""
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

def resolver(al, be, N, kmax=6, unidad=None):
    a, b = -np.log(1 - al), -np.log(1 - be)
    h = (unidad or a) / N
    K = int(np.ceil(kmax * a / h))
    L = 2 * K + 1                     # celdas 0..L-1
    t0 = np.arange(L) * h; t1 = t0 + h
    Wl = (np.exp(-np.clip(t0, a, b)) - np.exp(-b)) / (be - al)
    Wl[t0 >= b] = 0.0
    # variables: V, nu_{i,j} (1 <= i <= j <= K)
    pares = [(i, j) for i in range(1, K + 1) for j in range(i, K + 1)]
    rows, cols, vals = [], [], []
    for p, (i, j) in enumerate(pares):
        # +1 en celdas l < i  ((0, i h]);  -1 en celdas j <= l < i + j  ((j h, (i+j) h])
        for l in range(0, i):
            rows.append(l); cols.append(p + 1); vals.append(-1.0)
        for l in range(j, min(i + j, L)):
            rows.append(l); cols.append(p + 1); vals.append(1.0)
    for l in range(L):
        rows.append(l); cols.append(0); vals.append(-np.exp(-t1[l]))
    A = coo_matrix((vals, (rows, cols)), shape=(L, len(pares) + 1)).tocsr()
    # -Phi_l - V e^{-t1} <= -W_l
    c = np.zeros(len(pares) + 1); c[0] = 1.0
    r = linprog(c, A_ub=A, b_ub=-Wl, bounds=[(0, None)] * (len(pares) + 1), method="highs")
    return r.fun, r.x, pares, h, a

if __name__ == "__main__":
    al, be = float(sys.argv[1]), float(sys.argv[2])
    a = -np.log(1 - al); bb = -np.log(1 - be)
    d = (1 - be) * (bb - a) / (be - al)
    print(f"(alpha,beta)=({al},{be}) b/a={bb/a:.4f} alpha/(1-alpha)={al/(1-al):.6f} "
          f"sup_DFRA={(1+a-d)/((1-al)*(1+a)):.6f} sup_NWUE={1/(1-al)-d:.6f} delta-(1-al)(1+a)={d-(1-al)*(1+a):.4f}")
    for N in [int(x) for x in sys.argv[3:]]:
        V, x, pares, h, a = resolver(al, be, N)
        print(f"  N={N}: cota superior rigurosa V = {V:.6f}")
        nu = x[1:]
        idx = np.argsort(-nu)[:12]
        print("    pares con más masa (y1/a, y2/a, masa):",
              [(round(pares[k][0] * h / a, 3), round(pares[k][1] * h / a, 3), round(nu[k], 5)) for k in idx if nu[k] > 1e-9])
        sys.stdout.flush()
