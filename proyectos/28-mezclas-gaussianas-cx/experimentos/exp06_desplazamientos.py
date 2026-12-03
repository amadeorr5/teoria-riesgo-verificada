# Proyecto 28, PRUEBA_2 §2 (Q2): ¿vale (1.6) en el ejemplo? Es decir, N(0,I) <=_cx (1/3) sum_i N(x_i, lam^2 u_i u_i^T)
# para todo x_1 + x_2 + x_3 = 0. Discretización X^ = E[X | celda polar] (X^ <=_cx X): si el LP es infactible, X^ (y por lo tanto X)
# no es <=_cx Y. LP de acoplamiento de martingala general para X^ discreto: pi_i(x_j), c_i(x_j) = pi * (media relativa sobre la recta i),
# sum_i pi x_i + lam sum_i c u_i = x_j, sum pi = 1, E pi_i = 1/3, E c_i = 0, E (c - k pi)_+ <= p h(k) (k en grilla; relajación).
import numpy as np, sys
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
from scipy.stats import norm
ang = np.array([0, np.pi/3, 2*np.pi/3]); U = np.stack([np.cos(ang), np.sin(ang)], 1)
def celdas(Nr=10, Nt=36, rmax=4.5):
    rb = np.linspace(0, rmax, Nr+1); rb = np.append(rb, np.inf); tb = np.linspace(0, 2*np.pi, Nt+1)
    P, Xs = [], []
    for a, b in zip(rb[:-1], rb[1:]):
        mr = np.exp(-a*a/2) - (np.exp(-b*b/2) if np.isfinite(b) else 0)
        # E[R; a<R<b] para Rayleigh = int r^2 e^{-r^2/2} dr
        ER = (a*np.exp(-a*a/2) - (b*np.exp(-b*b/2) if np.isfinite(b) else 0)) + np.sqrt(np.pi/2)*(norm.cdf(b if np.isfinite(b) else 50)-norm.cdf(a))*2
        for t0, t1 in zip(tb[:-1], tb[1:]):
            w = mr*(t1-t0)/(2*np.pi)
            arc = np.array([np.sin(t1)-np.sin(t0), np.cos(t0)-np.cos(t1)])/(t1-t0)
            P.append(w); Xs.append(ER/mr*arc)
    return np.array(P), np.array(Xs)
def factible(lam, shifts, P, Xs, ks):
    J = len(P); K = len(ks); hk = norm.pdf(ks) - ks*(1-norm.cdf(ks))
    nP = 3*J; nC = 3*J; nS = 3*J*K; nv = nP+nC+nS
    iP = lambda i, j: i*J+j; iC = lambda i, j: nP+i*J+j; iS = lambda i, j, k: nP+nC+(i*J+j)*K+k
    Aeq = lil_matrix((J+3+3+2*J, nv)); beq = []; r = 0
    for j in range(J):
        for i in range(3): Aeq[r, iP(i, j)] = 1
        beq.append(1); r += 1
    for i in range(3):
        for j in range(J): Aeq[r, iP(i, j)] = P[j]
        beq.append(1/3); r += 1
    for i in range(3):
        for j in range(J): Aeq[r, iC(i, j)] = P[j]
        beq.append(0); r += 1
    for j in range(J):
        for d in range(2):
            for i in range(3): Aeq[r, iP(i, j)] = shifts[i, d]; Aeq[r, iC(i, j)] = lam*U[i, d]
            beq.append(Xs[j, d]); r += 1
    Aub = lil_matrix((3*J*K + 3*K, nv)); bub = np.zeros(3*J*K + 3*K); r = 0
    for i in range(3):
        for j in range(J):
            for kk, k in enumerate(ks):
                Aub[r, iC(i, j)] = 1; Aub[r, iP(i, j)] = -k; Aub[r, iS(i, j, kk)] = -1; r += 1
    for i in range(3):
        for kk in range(K):
            for j in range(J): Aub[r, iS(i, j, kk)] = P[j]
            bub[r] = hk[kk]/3; r += 1
    bounds = [(0, None)]*nP + [(None, None)]*nC + [(0, None)]*nS
    res = linprog(np.zeros(nv), A_ub=Aub.tocsr(), b_ub=bub, A_eq=Aeq.tocsr(), b_eq=np.array(beq), bounds=bounds, method='highs')
    return res.status
Nr, Nt, NK = (int(a) for a in (sys.argv[3:6] if len(sys.argv) > 5 else (10, 36, 29)))
P, Xs = celdas(Nr, Nt); ks = np.linspace(-3.5, 3.5, NK)
rng = np.random.default_rng(0)
lam = float(sys.argv[1]) if len(sys.argv) > 1 else 1.9
print('lam =', lam, ' celdas', len(P)); sys.stdout.flush()
print('sin desplazamiento:', factible(lam, np.zeros((3, 2)), P, Xs, ks)); sys.stdout.flush()
malos = 0
NIT = int(sys.argv[2]) if len(sys.argv) > 2 else 40
for it in range(NIT):
    d = rng.standard_normal((3, 2)); d -= d.mean(0); d /= np.abs(d).max()
    t = [0.05, 0.15, 0.3, 0.6, 1.0, 2.0][it % 6]
    st = factible(lam, t*d, P, Xs, ks)
    if st != 0: malos += 1
    print(f'it {it:2d} t={t:.2f} status={st}'); sys.stdout.flush()
print('infactibles:', malos, 'de', NIT)
