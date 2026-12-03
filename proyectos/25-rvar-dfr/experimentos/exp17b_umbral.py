"""exp17b: para alpha fijo, umbral en beta donde (i) el certificado de exp17 deja de valer (min H < 0) y
(ii) la familia rampa-meseta de exp14b supera a la geométrica alpha/(1-alpha). Bisección en beta."""
import sys, math
import numpy as np
from scipy.optimize import minimize
from exp17_certificado_C1 import analiza
from exp14b_familia import make

rf = make(float)

def cert_ok(al, be):
    return analiza(al, be, M=8000)[3] >= -1e-13

def familia_gana(al, be):
    a = -math.log(1 - al)
    Ym = max(12, 25 / a)
    obj = lambda p: -rf(al, be, abs(p[0]) + 1e-12, abs(p[1]) + 1e-12, Ym)[0]
    mejor = min((minimize(obj, [c0 * a, t0 * a], method="Nelder-Mead",
                          options={"xatol": 1e-9, "fatol": 1e-13, "maxiter": 3000})
                 for c0 in (0.1, 0.3, 0.6) for t0 in (0.05, 0.2, 0.5)), key=lambda r: r.fun)
    return -mejor.fun > al / (1 - al) * (1 + 1e-9), -mejor.fun

def biseccion(f, lo, hi, it=18):
    # f(lo) = True (vale / no gana), f(hi) = False
    for _ in range(it):
        m = 0.5 * (lo + hi)
        if f(m): lo = m
        else: hi = m
    return lo, hi

if __name__ == "__main__":
    for al in [float(x) for x in sys.argv[1:]]:
        bmax = 1 - (1 - al) ** 2   # b = 2a
        lo = al + 0.3 * (bmax - al)
        c1 = biseccion(lambda be: cert_ok(al, be), lo, bmax - 1e-9)
        c2 = biseccion(lambda be: not familia_gana(al, be)[0], lo, bmax - 1e-9, it=14)
        a = -math.log(1 - al)
        f = lambda be: -math.log(1 - be) / a
        # beta donde delta = (1-al)(1+a)
        def cond(be):
            b = -math.log(1 - be); d = (1 - be) * (b - a) / (be - al)
            return d - (1 - al) * (1 + a)
        c0 = biseccion(lambda be: cond(be) > 0, lo, bmax - 1e-9)
        print(f"alpha={al}: certificado vale hasta beta={c1[0]:.6f} (b/a={f(c1[0]):.4f}); familia supera a la geometrica desde beta={c2[1]:.6f} (b/a={f(c2[1]):.4f}); delta=(1-al)(1+a) en beta={c0[0]:.6f} (b/a={f(c0[0]):.4f})")
        sys.stdout.flush()
