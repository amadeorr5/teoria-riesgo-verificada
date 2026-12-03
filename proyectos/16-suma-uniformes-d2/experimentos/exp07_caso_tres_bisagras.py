"""Exp07 (R5): la escalera [4,8,10,12,13,14,15]/16, que el LP de exp06 no certifico con dos bisagras.
(1) Margen verdadero (LP primal exp01, malla fina). (2) Mejor certificado con k = 1, 2, 3 bisagras,
refinando la grilla de bisagras (H) y la malla (K). (3) Certificado convexo general (todas las bisagras)."""
import sys, itertools, numpy as np
from exp01_escaleras import armar, valor
from exp06_bisagras_lp import lp_cert
m = 16; eta = [x / m for x in (4, 8, 10, 12, 13, 14, 15)]
B = 2 * sum(1 - e for e in eta)
for fac in (4, 8):
    v, g = valor(eta, m * fac, armar(m * fac)); print(f"primal (malla 1/{m*fac}): max = {v:.6f}, B = {B:.6f}, margen = {B - v:.6f}", flush=True)
K = int(sys.argv[1]); H = int(sys.argv[2])
grid = [j / (m * H) for j in range(1, 2 * m * H)]
# todas las bisagras posibles en la grilla de nodos: certificado convexo general sobre la malla
v_all, _ = lp_cert(eta, m, K, [j / (m * K) for j in range(1, 2 * m * K)])
print(f"certificado con todas las bisagras de la malla 1/{m*K}: margen {v_all:.6f}", flush=True)
for k in (2,):
    best = (-9, None)
    for T in itertools.combinations(grid, k):
        v, p = lp_cert(eta, m, K, T)
        if v > best[0]: best = (v, T, p)
    print(f"k={k}, K={K}, H={H}: mejor margen {best[0]:.6f} con bisagras {[round(t*m*H) for t in best[1]]}/{m*H}, coef {np.round(best[2],4)}", flush=True)
