"""exp05: ¿simetria de la ley de W_{0:i:N} para TODOS los arranques i con r no constante?
Minimos cuadrados conjuntos en (p, r) para N = 4, 5, penalizando nada; se reporta el residuo
minimo entre soluciones con dispersion de r (max r - min r) > 0.1."""
import numpy as np
from scipy.optimize import least_squares
rng = np.random.default_rng(1)
def law(N, p, q, i, nmax=30):
    w = np.zeros(N+1); w[N] = 1.0; out = []
    for n in range(nmax+1):
        out.append(w[i]); new = np.zeros(N+1)
        for k in range(1, N):
            new[k] = p[k]*w[k+1] + q[k]*w[k-1] + (1-p[k]-q[k])*w[k]
        w = new
    out = np.array(out); return out/out.sum()
for N in (4, 5):
    best = np.inf; bestx = None
    for trial in range(60):
        def res(x):
            p = np.concatenate([[0], x[:N-1], [0]]); r = np.concatenate([[0], x[N-1:], [0]]); q = r*p
            return np.concatenate([law(N, p, q, i) - law(N, q, p, i) for i in range(1, N)])
        x0 = np.concatenate([rng.uniform(0.05, 0.25, N-1), rng.uniform(0.3, 2.5, N-1)])
        sol = least_squares(res, x0, bounds=(np.r_[[0.01]*(N-1), [0.05]*(N-1)], np.r_[[0.25]*(N-1), [3.0]*(N-1)]))
        rr = sol.x[N-1:]
        if rr.max() - rr.min() > 0.1 and np.linalg.norm(sol.fun) < best:
            best = np.linalg.norm(sol.fun); bestx = sol.x
    if bestx is None:
        print('N=%d: las 60 corridas convergieron a r casi constante (dispersion <= 0.1)' % N)
    else:
        print('N=%d: residuo minimo con r no constante = %.3e  en x = %s' % (N, best, np.round(bestx, 4)))
