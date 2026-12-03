"""exp02: búsqueda adversaria de F(a) <= 0 en la forma reducida (r = 1 sin pérdida: u = w^r, α = a/r):
  L = Σ_{T⊇B,|T|=m} P_T/e_b(T),  R = Σ_{|T|=m} P_T/e_b(C),  P_T = Σ_{ψ:[m]→T biy.} Π u_{ψ(i)}^{α_i},
  u_1 >= ... >= u_c >= 1,  α_1 >= ... >= α_b = 1 >= α_{b+1} >= ... >= α_m > 0,  m = c − k, b <= m <= c−1.
Se minimiza log(L/R) (en logaritmos, logsumexp) con Nelder–Mead desde puntos al azar. La conjetura dice L/R > 1."""
import itertools, math, sys
import numpy as np
from scipy.optimize import minimize
from scipy.special import logsumexp

PERMS = {}
def perms(m):
    if m not in PERMS: PERMS[m] = np.array(list(itertools.permutations(range(m))))
    return PERMS[m]

def log_esym(x, b):  # log e_b(e^x)
    return logsumexp([sum(s) for s in itertools.combinations(x, b)])

def logLR(x, al, b, c, m):
    """x = log u (decreciente, >= 0), al = α (longitud m)."""
    P = perms(m); out_L = []; out_R = []
    for T in itertools.combinations(range(c), m):
        A = np.outer(al, x[list(T)])            # A[i, j] = α_i log u_{T_j}
        lp = logsumexp(A[np.arange(m), P].sum(1))
        out_R.append(lp)
        if all(i in T for i in range(b)): out_L.append(lp - log_esym(x[list(T)], b))
    return logsumexp(out_L) - (logsumexp(out_R) - log_esym(x, b))

def desarma(z, b, c, m):
    # x: c valores >= 0 decrecientes (sumas acumuladas de softplus); α: arriba >= 1, abajo en (0,1]
    sp = lambda t: np.logaddexp(0, t)
    inc = sp(z[:c]); x = np.cumsum(inc[::-1])[::-1] - inc[-1] * 0  # x_c = sp(z_{c-1}) >= 0
    top = 1 + np.cumsum(sp(z[c:c + b - 1])[::-1])[::-1] if b > 1 else np.array([])
    q = 1 / (1 + np.exp(-z[c + b - 1:c + m - 1]))       # en (0,1)
    low = np.cumprod(q) if m > b else np.array([])
    al = np.concatenate([top, [1.0], low])
    return x, al

def busca(c, b, m, rng, nrest=20):
    dim = c + m - 1; mejor = (np.inf, None)
    for _ in range(nrest):
        z0 = rng.normal(0, 2, dim)
        f = lambda z: logLR(*desarma(z, b, c, m), b, c, m)
        res = minimize(f, z0, method="Nelder-Mead", options={"maxiter": 3000, "xatol": 1e-6, "fatol": 1e-12})
        if res.fun < mejor[0]: mejor = (res.fun, res.x)
    return mejor

if __name__ == "__main__":
    cmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    for c in range(3, cmax + 1):
        for b in range(1, c):
            for m in range(b, c):
                v, z = busca(c, b, m, rng, nrest=6 if c >= 7 else 12)
                x, al = desarma(z, b, c, m)
                print(f"c={c} b={b} k={c-m}: min log(L/R) = {v:.3e}  logu={np.round(x,2).tolist()} α={np.round(al,3).tolist()}", flush=True)
