# Proyecto 30, pregunta (3): S(1,beta) con scipy levy_stable (S1) y con la fórmula de Nolan (exp07); r = sin^2(pi G)/(pi g).
# Busca el tramo donde r baja más (caída relativa máxima entre x_i < x_j de la grilla).  [N]
import math, sys
import numpy as np
from scipy.stats import levy_stable
levy_stable.parameterization = 'S1'
exec(open('exp07_beta.py', encoding='utf-8').read().split("if __name__")[0])
for b in [float(v) for v in sys.argv[1:]]:
    xs = np.linspace(-12, 12, 241)
    Gs = levy_stable.cdf(xs, 1.0, b); gs = levy_stable.pdf(xs, 1.0, b)
    r = np.sin(np.pi*Gs)**2/(np.pi*gs)
    # caída máxima: max_{i<j} (r_i - r_j)/r_i
    best = (0, None, None)
    runmax = r[0]; imax = 0
    for j in range(1, len(r)):
        if r[j-1] > runmax: runmax, imax = r[j-1], j-1
        d = (runmax - r[j])/runmax
        if d > best[0]: best = (d, imax, j)
    if best[1] is None: print(f'beta {b}: r no decreciente en la grilla', flush=True); continue
    i, j = best[1], best[2]
    Gg = make(b); Gi, gi = Gg(xs[i]); Gj, gj = Gg(xs[j])
    try:
        ri = math.sin(math.pi*Gi)**2/(math.pi*gi); rj = math.sin(math.pi*Gj)**2/(math.pi*gj)
    except ZeroDivisionError:
        ri = rj = float('nan')   # la cuadratura propia falla (beta chico): queda sólo scipy
    print(f'beta {b}: r baja {best[0]:.3e} relativo entre x = {xs[i]:.2f} (G = {Gs[i]:.4f}) y x = {xs[j]:.2f} (G = {Gs[j]:.4f}); scipy r = {r[i]:.6f} -> {r[j]:.6f}; Nolan r = {ri:.6f} -> {rj:.6f}', flush=True)
