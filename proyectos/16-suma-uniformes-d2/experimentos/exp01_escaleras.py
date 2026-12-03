"""Exp01 (R5): para cada escalera u con umbrales distintos en la grilla 1/m,
max_{g en H_2} int N g  (LP en g constante por celdas de ancho 1/M, convexo solo
en los nodos) contra B = 2 sum (1 - eta_q).  Margen = B - max."""
import sys, itertools, numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

def armar(M, c=2.0):
    n = 2 * M                       # celdas [i/M,(i+1)/M], i = 0..2M-1
    A = lil_matrix((n + 1, n))      # stop-loss en x_j = j/M, j = 1..2M-1
    b = []
    rows = 0
    for j in range(1, n):
        for i in range(j, n):
            A[rows, i] = (2 * (i - j) + 1) / (2 * M * M)
        b.append((2 - j / M) ** 2 / 4); rows += 1
    A = A[:rows].tocsr()
    Aeq = np.vstack([np.ones(n) / M, (np.arange(n) + 0.5) / M ** 2])
    return A, np.array(b), Aeq, np.array([1.0, 1.0]), [(0, c)] * n

def xis(eta):
    r = len(eta); e = list(eta) + [1.0]
    return [max(e[q] + e[l - q] for q in range(max(0, l - r), min(r, l) + 1)) for l in range(2 * r)]
    # l indexa l+1 en el paper; q+q' = l (0-based) <=> (q+1)+(q'+1) = l+2

def valor(eta, M, LP):
    A, b, Aeq, beq, bnd = LP
    n = 2 * M
    N = np.zeros(n)
    for x in xis(eta):
        k = round(x * M)
        assert abs(k - x * M) < 1e-9
        N[k:] += 1
    r = linprog(-N / M, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq, bounds=bnd, method='highs')
    return -r.fun, r.x

if __name__ == '__main__':
    m = int(sys.argv[1]); fac = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    M = m * fac
    LP = armar(M)
    peor = []
    for mask in range(1, 2 ** (m - 1)):
        eta = [k / m for k in range(1, m) if mask >> (k - 1) & 1]
        v, g = valor(eta, M, LP)
        B = 2 * sum(1 - e for e in eta)
        peor.append((B - v, eta))
    peor.sort()
    print(f"m={m} M={M} escaleras={len(peor)}  margen minimo={peor[0][0]:.6f}")
    for mg, eta in peor[:8]:
        print(f"  margen {mg:.6f}  umbrales {[round(e*m) for e in eta]}/{m}")
    for r in range(1, m):
        de_r = [(mg, eta) for mg, eta in peor if len(eta) == r]
        if de_r:
            mg, eta = de_r[0]
            print(f"  r={r:2d}: margen minimo {mg:.6f} en {[round(e*m) for e in eta]}/{m}")
