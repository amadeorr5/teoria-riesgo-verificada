# exp09 (2026-12-03): DFRA con media 1. Formula candidata: sup RVaR_{a,b} = kappa / ((1-a)(1+y_a)), inf = 0 (b<1).
# Chequeos independientes de la formula de rayos:
#  (1) LP sobre g discretizada en una grilla de y (g_j >= 0, g_j/y_j no decreciente, media 1 por cuadratura exacta
#      de una g lineal a trozos), maximizando/minimizando RVaR (integral de g e^{-y} en [y_a, y_b]).
#  (2) leyes DFRA concretas: Weibull k<1, Gamma k<1 (DFR => DFRA), y mezclas al azar de rayos atomo+hueco,
#      con cuantiles calculados de la supervivencia (no de la formula).
import numpy as np
from scipy.optimize import linprog
from scipy import stats
def yq(u): return -np.log1p(-u)
def kappa(a, b):
    ya, yb = yq(a), yq(b)
    return ((1 - a) * (1 + ya) - (1 - b) * (1 + yb)) / (b - a)
def formula(a, b): return kappa(a, b) / ((1 - a) * (1 + yq(a)))

def lp(a, b, sense, Y=30.0, n=3000):
    # g lineal a trozos en nodos y_0=0<...<y_n=Y; cola: g(y) = g_n * y / Y para y > Y (pendiente minima compatible).
    ya, yb = yq(a), yq(b)
    ys = np.unique(np.concatenate([np.linspace(0, Y, n + 1), [ya, yb]]))
    m = len(ys)
    # pesos de cuadratura exacta para int g(y) w(y) dy, g lineal en cada tramo, w = e^{-y} restringida
    def pesos(lo, hi):
        W = np.zeros(m)
        for j in range(m - 1):
            x0, x1 = ys[j], ys[j + 1]
            L, H = max(x0, lo), min(x1, hi)
            if H <= L: continue
            h = x1 - x0
            # int_L^H (x1 - y)/h e^{-y} dy y int_L^H (y - x0)/h e^{-y} dy
            I0 = np.exp(-L) - np.exp(-H)
            I1 = (L + 1) * np.exp(-L) - (H + 1) * np.exp(-H)
            W[j] += (x1 * I0 - I1) / h
            W[j + 1] += (I1 - x0 * I0) / h
        return W
    wmean = pesos(0, Y); wmean[-1] += (Y + 1) * np.exp(-Y) / Y * 1.0 * 1  # cola: int_Y^inf g_n y/Y e^{-y}
    wr = pesos(ya, yb) / (b - a)
    # restricciones: g_0 = 0; g_j/y_j <= g_{j+1}/y_{j+1} (j>=1); g >= 0
    A, rhs = [], []
    for j in range(1, m - 1):
        row = np.zeros(m); row[j] = 1 / ys[j]; row[j + 1] = -1 / ys[j + 1]; A.append(row); rhs.append(0)
    bounds = [(0, 0)] + [(0, None)] * (m - 1)
    c = -wr if sense == 'max' else wr
    res = linprog(c, A_ub=np.array(A), b_ub=rhs, A_eq=wmean[None, :], b_eq=[1], bounds=bounds, method='highs')
    return wr @ res.x

def rvar_ley(Sf, a, b, xmax=400):
    # cuantil izquierdo desde la supervivencia, integrado por punto medio en u
    us = a + (b - a) * (np.arange(4000) + 0.5) / 4000
    xs = np.concatenate([[0.0], np.geomspace(1e-8, xmax, 200000)])
    Fx = 1 - Sf(xs)
    idx = np.searchsorted(Fx, us, side='left')
    return xs[np.minimum(idx, len(xs) - 1)].mean()

if __name__ == '__main__':
    rng = np.random.default_rng(7)
    pares = [(0.5, 0.9), (0.9, 0.99), (0.8, 0.95), (0.3, 0.6), (0.0, 0.7), (0.95, 0.999)]
    print("(1) LP sobre g con g(y)/y no decreciente, media 1")
    for a, b in pares:
        print(f"  RVaR({a},{b}): formula sup={formula(a,b):.5f}  LP sup={lp(a,b,'max'):.5f}   LP inf={lp(a,b,'min'):.5f} (formula inf 0)")
    print("(2) leyes DFRA concretas, media 1: max de RVaR/sup y min de RVaR")
    for a, b in pares:
        sup = formula(a, b); vals = []
        for k in [0.4, 0.7, 0.95]:   # Weibull media 1
            from math import gamma
            lam = 1 / gamma(1 + 1 / k)
            vals.append(rvar_ley(lambda x, k=k, lam=lam: np.exp(-(x / lam) ** k), a, b))
        for k in [0.3, 0.6, 0.9]:    # Gamma media 1
            vals.append(rvar_ley(lambda x, k=k: stats.gamma.sf(x, k, scale=1 / k), a, b))
        for _ in range(8):           # mezcla de rayos atomo+hueco: g = sum w_i e^{c_i}/(1+c_i) y 1{y>c_i}
            cs = rng.uniform(0, 5, 3); w = rng.dirichlet(np.ones(3))
            ys = np.linspace(0, 60, 600001)
            g = sum(wi * np.exp(ci) / (1 + ci) * ys * (ys > ci) for wi, ci in zip(w, cs))
            us = a + (b - a) * (np.arange(4000) + 0.5) / 4000
            vals.append(np.interp(yq(us), ys, g).mean())
        vals = np.array(vals)
        print(f"  RVaR({a},{b}): sup={sup:.4f}  max RVaR/sup={vals.max()/sup:.4f}  min RVaR={vals.min():.4f}  violaciones={int((vals > sup * (1 + 1e-6)).sum())}")
