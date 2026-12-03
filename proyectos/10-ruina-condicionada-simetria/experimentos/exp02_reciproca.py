"""exp02: ¿hay r(i) = q(i)/p(i) no constante con la ley de W_{0:i:N} simetrica en p y q?
N = 4, 5. Se fijan p(.) y r(1) al azar y se buscan r(2..N-1) por minimos cuadrados sobre
P(W = n) - P(W' = n), n <= 30, desde 30 arranques aleatorios. Se reporta el residuo minimo
entre las soluciones con max|r(k) - r(1)| > 0.05 (o sea, lejos de r constante)."""
import numpy as np
from scipy.optimize import least_squares
rng = np.random.default_rng(0)
def law(N, p, q, i, nmax=30):
    w = np.zeros(N+1); w[N] = 1.0; out = []
    for n in range(nmax+1):
        out.append(w[i])
        new = np.zeros(N+1)
        for k in range(1, N):
            new[k] = p[k]*w[k+1] + q[k]*w[k-1] + (1-p[k]-q[k])*w[k]
        w = new
    out = np.array(out); return out/out.sum()
for N in (4, 5):
    for i in range(1, N):
        best_far = np.inf; best_any = np.inf
        for trial in range(30):
            p = np.zeros(N+1); p[1:N] = rng.uniform(0.05, 0.25, N-1)
            r1 = rng.uniform(0.3, 2.5)
            def res(rr):
                r = np.concatenate([[0, r1], rr, [0]])
                q = r*p
                if np.any(p[1:N]*(1+r[1:N]) > 1): return 10*np.ones(31)
                return law(N, p, q, i) - law(N, q, p, i)
            x0 = rng.uniform(0.3, 2.0, N-2)
            sol = least_squares(res, x0, bounds=(1e-3, 3.0))
            d = np.max(np.abs(sol.x - r1)); c = np.linalg.norm(sol.fun)
            best_any = min(best_any, c)
            if d > 0.05: best_far = min(best_far, c)
        print('N=%d i=%d: residuo minimo (cualquier r) = %.2e ; lejos de r constante = %.2e' % (N, i, best_any, best_far))
