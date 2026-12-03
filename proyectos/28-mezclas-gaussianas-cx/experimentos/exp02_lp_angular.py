# Proyecto 28, Q1. Familia simétrica: X ~ N(0, I_2), Y ~ (1/3) sum_i N(0, lam^2 u_i u_i^T), rectas a 0, 60, 120 grados.
# A mano: (1.7) <=> lam >= sqrt(3); (1.5) <=> lam >= 2.
# Construcción de martingala angular: dado X = R e(theta), elegir la recta i con prob. pi_i(theta) y g_i con media
# condicional R mu_i(theta), con e(theta) = sum_i pi_i mu_i lam u_i. Basta que, bajo theta ~ pi_i(theta) dtheta/(2 pi p_i),
# mu_i(Theta) <=_cx cos U (U uniforme): entonces R mu_i <=_cx R cos U ~ N(0,1) (R Rayleigh independiente).
# Con c_i = pi_i mu_i, la condición E(|mu|-k)_+ <= E(|cos U|-k)_+ es lineal: mean_theta (|c_i| - k pi_i)_+ <= p_i h(k).
# LP de factibilidad (HiGHS) en una grilla de theta y de k; bisección en lam.
import numpy as np, sys
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
def h(k): return (2/np.pi)*(np.sqrt(1-k*k) - k*np.arccos(k))
ang = np.array([0, np.pi/3, 2*np.pi/3]); U = np.stack([np.cos(ang), np.sin(ang)], 1)
p = np.array([1/3, 1/3, 1/3])
def factible(lam, N=120, K=40):
    th = (np.arange(N)+0.5)*np.pi/N; ks = np.linspace(0, 1, K, endpoint=False)
    nP, nC = 3*N, 3*N; nS = 3*N*K; nv = nP+nC+nS
    iP = lambda i, j: i*N+j; iC = lambda i, j: nP+i*N+j; iS = lambda i, j, k: nP+nC+(i*N+j)*K+k
    Aeq = lil_matrix((N+3+2*N, nv)); beq = []
    r = 0
    for j in range(N):
        for i in range(3): Aeq[r, iP(i, j)] = 1
        beq.append(1); r += 1
    for i in range(3):
        for j in range(N): Aeq[r, iP(i, j)] = 1/N
        beq.append(p[i]); r += 1
    for j in range(N):
        for d in range(2):
            for i in range(3): Aeq[r, iC(i, j)] = lam*U[i, d]
            beq.append([np.cos(th[j]), np.sin(th[j])][d]); r += 1
    rows = 3*N*K*2 + 3*K
    Aub = lil_matrix((rows, nv)); bub = np.zeros(rows); r = 0
    for i in range(3):
        for j in range(N):
            for kk, k in enumerate(ks):
                for sg in (1, -1):   # sg*c - k*pi - s <= 0
                    Aub[r, iC(i, j)] = sg; Aub[r, iP(i, j)] = -k; Aub[r, iS(i, j, kk)] = -1; r += 1
    for i in range(3):
        for kk, k in enumerate(ks):
            for j in range(N): Aub[r, iS(i, j, kk)] = 1/N
            bub[r] = p[i]*h(k); r += 1
    bounds = [(0, None)]*nP + [(None, None)]*nC + [(0, None)]*nS
    res = linprog(np.zeros(nv), A_ub=Aub.tocsr(), b_ub=bub, A_eq=Aeq.tocsr(), b_eq=np.array(beq), bounds=bounds, method='highs')
    return res.status == 0, res
lo, hi = np.sqrt(3), 2.0
ok, _ = factible(2.0); print('lam = 2 factible:', ok); sys.stdout.flush()
ok, _ = factible(np.sqrt(3)); print('lam = sqrt(3) factible:', ok); sys.stdout.flush()
for _ in range(12):
    mid = (lo+hi)/2; ok, _ = factible(mid)
    if ok: hi = mid
    else: lo = mid
    print(f'lam = {mid:.5f}: {"factible" if ok else "infactible"}'); sys.stdout.flush()
print('umbral de la construcción angular ~', (lo+hi)/2, ' (sqrt3 =', np.sqrt(3), ')')
