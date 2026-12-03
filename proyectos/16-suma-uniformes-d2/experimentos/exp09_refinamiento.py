"""Exp09 (R5): refinamiento local de la cota superior (regla del punto medio, Jensen) del margen de
certificados de dos bisagras para [4,8,10,12,13,14,15]/16: mejores pares en 1/64, luego entorno +-1/32
con bisagras en 1/256 y malla 1/256."""
import itertools, numpy as np
from scipy.optimize import linprog
from exp01_escaleras import xis
m = 16; eta = [x / m for x in (4, 8, 10, 12, 13, 14, 15)]; B = 2 * sum(1 - e for e in eta)
def hacer(K):
    L = 2 * m * K; h = 1 / (m * K); s = np.arange(L + 1) * h; mid = s[:-1] + h / 2
    N = np.zeros(L)
    for x in xis(eta): N[round(x * m * K):] += 1
    def lp(T):
        k = len(T)
        Phi = np.zeros((L + 1, 2 + k)); Phi[:, 0] = 1; Phi[:, 1] = s
        Pm = np.zeros((L, 2 + k)); Pm[:, 0] = 1; Pm[:, 1] = mid
        for i, t in enumerate(T): Phi[:, 2 + i] = np.maximum(s - t, 0); Pm[:, 2 + i] = np.maximum(mid - t, 0)
        w = np.full(L + 1, h); w[0] = w[-1] = h / 2
        cost = np.r_[0.5 * w @ Phi, np.full(L, 2 * h)]
        r = linprog(cost, A_ub=np.hstack([-Pm, -np.eye(L)]), b_ub=-N,
                    bounds=[(None, None)] * 2 + [(0, None)] * (k + L), method='highs')
        return B - r.fun
    return lp
lp4 = hacer(4)   # malla 1/64
res = sorted(((lp4(T), T) for T in itertools.combinations([j / 64 for j in range(1, 128)], 2)), reverse=True)
cand = []
for v, T in res:
    if all(max(abs(T[0] - c[0]), abs(T[1] - c[1])) > 2 / 64 for c in cand): cand.append(T)
    if len(cand) == 6: break
lp16 = hacer(16)  # malla 1/256
for T in cand:
    loc = [(lp16((a, b)), a, b) for a in np.arange(T[0] - 8 / 256, T[0] + 8.5 / 256, 1 / 256)
           for b in np.arange(T[1] - 8 / 256, T[1] + 8.5 / 256, 1 / 256) if 0 < a < b < 2]
    v, a, b = max(loc)
    print(f"candidato {[round(t*64) for t in T]}/64 (cota {lp4(T):.5f}) -> refinado: cota sup. {v:.6f} en ({a*256:.0f}, {b*256:.0f})/256", flush=True)
