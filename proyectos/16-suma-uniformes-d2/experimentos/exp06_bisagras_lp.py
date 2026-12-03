"""Exp06 (R5): certificados convexos con k bisagras, por LP exacto (conservador).
phi(s) = a + b s + sum_i c_i (s - t_i)^+, c_i >= 0, bisagras t_i en la grilla 1/(H m).
Malla de nodos 1/(K m) que contiene umbrales xi y bisagras; en cada celda N es constante
y phi lineal, asi que (N - phi)^+ es convexa en la celda y la regla del trapecio la acota
por arriba: el valor del LP es >= el verdadero, y margen >= 0 certifica la escalera."""
import sys, itertools, numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix
from exp01_escaleras import xis

def lp_cert(eta, m, K, hinges):
    L = 2 * m * K; s = np.arange(L + 1) / (m * K); h = 1 / (m * K)
    N = np.zeros(L)                         # N en la celda [s_i, s_{i+1})
    for x in xis(eta): N[round(x * m * K):] += 1
    k = len(hinges)
    nv = 2 + k + 2 * L                      # a, b, c_1..c_k, zL_0.., zR_0..
    # phi(s_j) = a + b s_j + sum c_i (s_j - t_i)^+
    Phi = np.zeros((L + 1, 2 + k)); Phi[:, 0] = 1; Phi[:, 1] = s
    for i, t in enumerate(hinges): Phi[:, 2 + i] = np.maximum(s - t, 0)
    cost = np.zeros(nv)
    w = np.full(L + 1, h); w[0] = w[-1] = h / 2          # trapecio de phi (exacto)
    cost[:2 + k] = 0.5 * w @ Phi
    cost[2 + k:] = 2 * h / 2
    A = lil_matrix((2 * L, nv)); bub = np.zeros(2 * L)
    for i in range(L):
        # zL_i >= N_i - phi(s_i)  <=>  -phi(s_i) - zL_i <= -N_i
        A[2 * i, :2 + k] = -Phi[i]; A[2 * i, 2 + k + i] = -1; bub[2 * i] = -N[i]
        A[2 * i + 1, :2 + k] = -Phi[i + 1]; A[2 * i + 1, 2 + k + L + i] = -1; bub[2 * i + 1] = -N[i]
    bnd = [(None, None), (None, None)] + [(0, None)] * k + [(0, None)] * (2 * L)
    r = linprog(cost, A_ub=csr_matrix(A), b_ub=bub, bounds=bnd, method='highs')
    B = 2 * sum(1 - e for e in eta)
    return B - r.fun, r.x[:2 + k]

def mejor_k(eta, m, K, H, k):
    grid = [j / (m * H) for j in range(1, 2 * m * H)]
    best = (-9, None)
    for T in itertools.combinations(grid, k):
        v, p = lp_cert(eta, m, K, T)
        if v > best[0]: best = (v, T)
        if v >= 0 and k > 1: break
    return best

if __name__ == '__main__':
    m, K, H = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    falla1 = []; tot = 0
    mascaras = range(1, 2 ** (m - 1))
    if len(sys.argv) > 4:                   # muestra al azar de tamano argv[4]
        rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 0)
        mascaras = rng.choice(np.arange(1, 2 ** (m - 1)), size=int(sys.argv[4]), replace=False).tolist()
    for mask in mascaras:
        eta = [j / m for j in range(1, m) if mask >> (j - 1) & 1]
        if len(eta) < 2: continue
        tot += 1
        v1, T1 = mejor_k(eta, m, K, H, 1)
        if v1 < 0: falla1.append((eta, v1))
    print(f"m={m} K={K} H={H}: {tot} escaleras r>=2; sin certificado de 1 bisagra: {len(falla1)}", flush=True)
    malos = 0
    for eta, v1 in falla1:
        v2, T2 = mejor_k(eta, m, K, H, 2)
        tag = "OK" if v2 >= 0 else "FALLA"
        if v2 < 0: malos += 1
        print(f"  {[round(e*m) for e in eta]}/{m}: 1 bisagra {v1:.5f}; 2 bisagras {v2:.5f} en {[round(t*m*H) for t in T2]}/{m*H} {tag}", flush=True)
    print(f"RESUMEN m={m}: sin certificado de 2 bisagras: {malos}")
