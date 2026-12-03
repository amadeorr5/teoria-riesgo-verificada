"""Exp10 (R5): certificado conservador (exp06, trapecio) con TRES bisagras para [4,8,10,12,13,14,15]/16:
se fijan dos bisagras cerca del optimo de exp09 y se barre la tercera."""
import itertools, numpy as np
from exp06_bisagras_lp import lp_cert
m = 16; eta = [x / m for x in (4, 8, 10, 12, 13, 14, 15)]
best = (-9, None)
for a, b in itertools.product(range(24, 33), range(86, 97)):
    for c in range(1, 128):
        T = sorted({a / 64, b / 64, c / 64})
        if len(T) < 3: continue
        v, p = lp_cert(eta, m, 4, T)
        if v > best[0]: best = (v, T, p)
    if best[0] > 0.01: break
v, T, p = best
print(f"tres bisagras: margen certificado (conservador, malla 1/64) {v:.6f} con bisagras {[round(t*64) for t in T]}/64, coef {np.round(p, 4)}")
