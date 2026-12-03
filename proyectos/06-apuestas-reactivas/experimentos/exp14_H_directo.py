"""exp14: H_j = (E_j - O_j) V >= 0 coeficiente a coeficiente (condición suficiente para B_j, ver exp13),
con convoluciones directas (sin FFT). Se reporta min_a H_j(a) / (E_j V)(a)."""
import sys
import numpy as np
from exp05_supersolucion import vcoef

n = int(sys.argv[1]) if len(sys.argv) > 1 else 2 ** 13
for t in [0.05, 0.1, 0.15, 0.2, 0.24, 0.249, 0.25]:
    v = vcoef(t, n)
    pi = np.zeros(n); pi[0] = 1.0
    out = []
    for j in range(8):
        W = np.convolve(pi, v)[:n]; E, O = W[0::2], W[1::2]
        m = len(E)
        A = np.convolve(E, v[:m])[:m]; Bo = np.convolve(O, v[:m])[:m]
        r = (A - Bo) / A
        out.append(f"{r.min():.4f}@{int(r.argmin())}")
        pi = np.zeros(n); pi[:m] = E
    print(f"t={t}: min H_j/(E_jV) para j=0..7: " + " ".join(out), flush=True)
