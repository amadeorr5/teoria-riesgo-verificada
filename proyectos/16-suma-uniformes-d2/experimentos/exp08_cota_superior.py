"""Exp08 (R5): cota SUPERIOR del margen de certificados de dos bisagras para [4,8,10,12,13,14,15]/16.
Para bisagras fijas en nodos, (N - phi)^+ es convexa en cada celda, asi que por Jensen
int_celda >= h (N - phi(punto medio))^+: el LP con esa regla da margen >= el verdadero (cota superior).
Se barre todo par de bisagras en la grilla 1/(m H). Ademas, la cota superior para una bisagra y para
el certificado general (todas las bisagras)."""
import sys, itertools, numpy as np
from scipy.optimize import linprog
from exp01_escaleras import xis
m = 16; eta = [x / m for x in (4, 8, 10, 12, 13, 14, 15)]; B = 2 * sum(1 - e for e in eta)
K, H = int(sys.argv[1]), int(sys.argv[2])
L = 2 * m * K; h = 1 / (m * K); s = np.arange(L + 1) * h; mid = s[:-1] + h / 2
N = np.zeros(L)
for x in xis(eta): N[round(x * m * K):] += 1
def lp_lib(T):
    k = len(T)
    Phi = np.zeros((L + 1, 2 + k)); Phi[:, 0] = 1; Phi[:, 1] = s
    Pm = np.zeros((L, 2 + k)); Pm[:, 0] = 1; Pm[:, 1] = mid
    for i, t in enumerate(T): Phi[:, 2 + i] = np.maximum(s - t, 0); Pm[:, 2 + i] = np.maximum(mid - t, 0)
    w = np.full(L + 1, h); w[0] = w[-1] = h / 2
    cost = np.r_[0.5 * w @ Phi, np.full(L, 2 * h)]
    A = np.hstack([-Pm, -np.eye(L)])
    r = linprog(cost, A_ub=A, b_ub=-N, bounds=[(None, None)] * 2 + [(0, None)] * (k + L), method='highs')
    return B - r.fun
grid = [j / (m * H) for j in range(1, 2 * m * H)]
print("general (todas las bisagras en nodos 1/%d): cota sup. del margen %.6f" % (m * K, lp_lib([j * h for j in range(1, L)])), flush=True)
print("una bisagra: max cota sup. %.6f" % max(lp_lib([t]) for t in grid), flush=True)
best = -9; arg = None
for T in itertools.combinations(grid, 2):
    v = lp_lib(T)
    if v > best: best, arg = v, T
print("dos bisagras en 1/%d: max cota sup. del margen %.6f en %s" % (m * H, best, [round(t * m * H) for t in arg]), flush=True)
