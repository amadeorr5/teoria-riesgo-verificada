# I(delta) = inf P(0<X<delta) sobre X log-concava, EX=0, EX^2=1.
# Por el Teorema th:2-piece de Pinelis (arXiv:2610.10289) alcanza minimizar sobre densidades de
# dos trozos exponenciales (F_2). Busqueda numerica en F_2 y en las subfamilias de un parametro
# F_1 (exponencial truncada) y F_{2,inf} (Laplace asimetrica). Integrales estables: Gauss-Legendre
# en trozos finitos, formulas cerradas en trozos infinitos.
import numpy as np, math, sys
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
GX, GW = np.polynomial.legendre.leggauss(160)

def piece(s, p, q):
    """[int_p^q y^k e^{s y} dy for k=0,1,2]."""
    if p == -math.inf:   # s>0, q finito
        e = math.exp(s*q); return np.array([e/s, e*(q/s - 1/s**2), e*(q*q/s - 2*q/s**2 + 2/s**3)])
    if q == math.inf:    # s<0, p finito
        t = -s; e = math.exp(-t*p); return np.array([e/t, e*(p/t + 1/t**2), e*(p*p/t + 2*p/t**2 + 2/t**3)])
    y = (q - p)/2*GX + (q + p)/2; w = (q - p)/2*GW*np.exp(s*y)
    return np.array([w.sum(), (w*y).sum(), (w*y*y).sum()])

def mass(s, p, y):   # int_p^y e^{s x} dx, y>=p
    if y <= p: return 0.0
    if p == -math.inf: return math.exp(s*y)/s
    if abs(s) < 1e-14: return y - p
    return math.exp(s*p)*math.expm1(s*(y - p))/s

def window(a, b, al, be, d):
    M = piece(al, a, 0.0) + piece(-be, 0.0, b)
    Z = M[0]; m = M[1]/Z; v = M[2]/Z - m*m
    if not (v > 0): return np.inf
    s = math.sqrt(v)
    def C(y):
        if y <= a: return 0.0
        if y <= 0: return mass(al, a, y)
        return mass(al, a, 0.0) + mass(-be, 0.0, min(y, b))
    return (C(m + s*d) - C(m))/Z

def decode(th, kind):
    if kind == 'FF':   # soporte (-t, 1-t), quiebre en 0
        t = 1/(1 + math.exp(-th[0])); a, b = -t, 1 - t
        al = th[1]; be = -al + math.exp(th[2])
    elif kind == 'FI':  # (a, inf), pendiente derecha -1
        if th[0] > 9.2: return None   # |a| <= 1e4 (evita soportes degenerados)
        a = -math.exp(th[0]); b = math.inf; be = 1.0; al = -1 + math.exp(th[1])
    else:               # 'IF': (-inf, b), pendiente izquierda 1
        if th[0] > 9.2: return None
        a = -math.inf; b = math.exp(th[0]); al = 1.0; be = -1 + math.exp(th[1])
    if abs(al) > 400 or abs(be) > 400: return None
    return a, b, al, be

def obj(th, kind, d):
    try: p = decode(th, kind)
    except (OverflowError, ValueError): return 10.0
    if p is None: return 10.0
    try: w = window(*p, d)
    except (OverflowError, ZeroDivisionError, ValueError): return 10.0
    return w if np.isfinite(w) else 10.0

def F1(c, d): return window(-0.5, 0.5, c, -c, d)   # e^{c y} en (-1/2,1/2)
def F2inf(h, d):
    k = 1/math.sqrt(1 - 1/h**2); return window(-math.inf, math.inf, h, k, d)

E = lambda d: math.exp(-1)*(1 - math.exp(-d))
U = lambda d: min(d, 3**.5)/(2*3**.5)
ds = [float(x) for x in sys.argv[2:]] or [0.05, 0.1, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0, 5.0, 8.0]
for d in ds:
    cs = np.linspace(-80, 80, 16001); v1 = [F1(c, d) for c in cs]; i1 = int(np.argmin(v1))
    r1 = minimize(lambda x: F1(x[0], d), [cs[i1]], method='Nelder-Mead', options={'xatol':1e-12,'fatol':1e-15})
    hs = 1 + np.logspace(-6, 3, 3000); v2 = [F2inf(h, d) for h in hs]; i2 = int(np.argmin(v2))
    best = {}
    for kind, dim in [('FF', 3), ('FI', 2), ('IF', 2)]:
        b = (np.inf, None)
        for _ in range(100):
            th0 = rng.normal(0, 2, dim)
            r = minimize(obj, th0, args=(kind, d), method='Nelder-Mead',
                         options={'xatol': 1e-11, 'fatol': 1e-14, 'maxiter': 6000})
            if r.fun < b[0]: b = (r.fun, decode(r.x, kind))
        best[kind] = b
    print(f"d={d}: F1 {r1.fun:.12f} (c={r1.x[0]:.5f}) | F2inf {v2[i2]:.10f} (h={hs[i2]:.4g}) | unif {U(d):.8f} exp {E(d):.8f}", flush=True)
    for k, b in best.items():
        print(f"     F2[{k}] {b[0]:.12f}  (a,b,al,be)={tuple(round(float(x),6) for x in b[1])}", flush=True)
