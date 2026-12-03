"""exp19: NWUE y DMRL con media 1 y E X^2 = m2. Formulación en M = tau' (tau(y) = TVaR_{1-e^{-y}}):
  RVaR = 1 + int w M,  w = 1 en [0,a), -cb en [a,b), 0 después, cb = (1-beta)/(beta-alpha) * ... = e^{-b}/(beta-alpha);
  E X^2 = 1 + int M^2 e^{-y} dy.
NWUE: phi = M e^{-y} no creciente, e^{-y} <= phi <= 1.  DMRL: M no creciente en [0,1].
Se comparan las fórmulas cerradas con SLSQP sobre M constante a trozos (grilla), y con leyes al azar de cada clase."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(1)
H, Y = 0.1, 12.0
y = np.arange(0, Y, H); n = len(y)
ylo, yhi = y, y + H
def ints(a, b):
    """pesos exactos de int w M y de int M^2 e^{-y} para M constante en cada celda (cola M=Mtail fuera de [0,Y))."""
    cb = np.exp(-b) / (np.exp(-a) - np.exp(-b))
    w = (np.clip(np.minimum(yhi, a) - ylo, 0, None)
         - cb * np.clip(np.minimum(yhi, b) - np.maximum(ylo, a), 0, None))
    e = np.exp(-ylo) - np.exp(-yhi)
    return w, e, cb
def V_nwue(al, be, m2):
    a, b = -np.log(1 - al), -np.log(1 - be); de = (1 - be) * (b - a) / (be - al); ka = 1 + a - de
    r = np.sqrt(np.exp(a) * max(m2 - 2, 0)); r = min(r, np.exp(a) - 1)
    return ka + r - np.log(1 + r)
def W_nwue(al, be, m2):
    a, b = -np.log(1 - al), -np.log(1 - be); de = (1 - be) * (b - a) / (be - al); ka = 1 + a - de
    cb = np.exp(-b) / (be - al)
    rb = np.sqrt(np.exp(b) * max(m2 - 2, 0))
    if rb >= np.exp(b) - 1: return 0.0
    c = b - np.log(1 + rb)
    return c if c <= a else ka - cb * (rb - np.log(1 + rb))
def V_dmrl(al, be, m2):
    a, b = -np.log(1 - al), -np.log(1 - be); cb = np.exp(-b) / (be - al); L = b - a
    if m2 <= 1 + al: return 1 + a * np.sqrt((m2 - 1) / al)
    eps = np.exp(a) * (2 - m2)
    if eps <= 0: return 1 + a - cb * L
    D = min(L, np.log(1 / eps)); d = np.linspace(0, D, 40001)
    return 1 + a - cb * (d + (L - d) * np.sqrt(np.maximum(0, 1 - eps * np.exp(d)))).min()

def opt(clase, al, be, m2, signo):
    a, b = -np.log(1 - al), -np.log(1 - be); w, e, cb = ints(a, b)
    tailQ = np.exp(-Y)  # cola: NWUE M = 1; DMRL M = 0 (se suma aparte)
    if clase == 'nwue':
        # phi_i = e^{-y_{i}} + s_i, s>=0... usamos phi no creciente: phi_i = 1 - cumsum(t), t>=0, phi_i >= e^{-ylo_i}
        def M(t): phi = 1 - np.cumsum(t); return phi * np.exp(ylo)
        x0 = np.full(n, 0.0); x0[0] = 0.0; x0 = np.diff(np.concatenate([[1], np.exp(-ylo)]))*-1
        cons = [{'type': 'ineq', 'fun': lambda t: (1 - np.cumsum(t)) - np.exp(-ylo)},
                {'type': 'eq', 'fun': lambda t: 1 + (M(t) ** 2 * e).sum() + tailQ - m2}]
        bounds = [(0, 1)] * n
    else:
        def M(t): return np.cumsum(t[::-1])[::-1]
        x0 = np.zeros(n); x0[-1] = 0.0; x0[int(min(b, Y - 1) / H)] = 0.7
        cons = [{'type': 'ineq', 'fun': lambda t: 1 - t.sum()},
                {'type': 'eq', 'fun': lambda t: 1 + (M(t) ** 2 * e).sum() - m2}]
        bounds = [(0, 1)] * n
    f = lambda t: -signo * (1 + (w * M(t)).sum())
    best = None
    for k in range(4):
        x = x0 if k == 0 else np.abs(x0 + 0.02 * rng.standard_normal(n)) / 2
        r = minimize(f, x, method='SLSQP', bounds=bounds, constraints=cons, options={"maxiter": 3000, 'ftol': 1e-12})
        if r.success and (best is None or r.fun < best.fun): best = r
    return float("nan") if best is None else -signo * best.fun

def azar(clase, al, be, N=4000):
    """leyes al azar de la clase: devuelve (m2, RVaR) y el peor exceso contra la fórmula."""
    a, b = -np.log(1 - al), -np.log(1 - be); w, e, cb = ints(a, b)
    peorV = peorW = -np.inf
    for _ in range(N):
        if clase == 'nwue':
            k = rng.integers(1, 6); cortes = np.sort(rng.uniform(0, 6, k)); niveles = np.sort(rng.uniform(0, 1, k))[::-1]
            phi = np.ones(n)
            for c, l in zip(cortes, niveles): phi = np.where(ylo >= c, np.minimum(phi, l), phi)
            phi = np.maximum(phi, np.exp(-ylo)); Mv = phi * np.exp(ylo); tq = np.exp(-Y)
        else:
            k = rng.integers(1, 6); cortes = np.sort(rng.uniform(0, 6, k)); niveles = np.sort(rng.uniform(0, 1, k))[::-1]
            Mv = np.ones(n) * rng.uniform(0.3, 1)
            for c, l in zip(cortes, niveles): Mv = np.where(ylo >= c, np.minimum(Mv, l), Mv)
            tq = 0.0
        m2 = 1 + (Mv ** 2 * e).sum() + tq; R = 1 + (w * Mv).sum()
        if clase == 'nwue':
            peorV = max(peorV, R - V_nwue(al, be, m2)); peorW = max(peorW, W_nwue(al, be, m2) - R)
        else:
            peorV = max(peorV, R - V_dmrl(al, be, m2))
    return peorV, peorW

for al, be in ((0.5, 0.9), (0.3, 0.7), (0.9, 0.99), (0.1, 0.5)):
    a = -np.log(1 - al); b = -np.log(1 - be)
    print(f"--- alpha={al} beta={be}: NWUE umbral sup e^a+e^-a={np.exp(a)+np.exp(-a):.4f}, inf e^b+e^-b={np.exp(b)+np.exp(-b):.4f}", flush=True)
    for m2 in (2.2, 2.6, 4.0):
        print(f"  NWUE m2={m2}: sup fórmula {V_nwue(al,be,m2):.5f} SLSQP {opt('nwue',al,be,m2,1):.5f} | inf fórmula {W_nwue(al,be,m2):.5f} SLSQP {opt('nwue',al,be,m2,-1):.5f}", flush=True)
    for m2 in (1.2, 1 + al, 1.5 + al / 2, 1.9):
        if m2 >= 2: continue
        print(f"  DMRL m2={m2:.4f}: sup fórmula {V_dmrl(al,be,m2):.5f} SLSQP {opt('dmrl',al,be,m2,1):.5f} | inf SLSQP {opt('dmrl',al,be,m2,-1):.5f}", flush=True)
    pv, pw = azar('nwue', al, be); qv, _ = azar('dmrl', al, be)
    print(f"  azar: NWUE max(R - V) = {pv:.2e}, max(W - R) = {pw:.2e}; DMRL max(R - V) = {qv:.2e}", flush=True)
