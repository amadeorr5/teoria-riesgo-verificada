"""exp20: DMRL con media 1 y E X^2 = m2 en [1+alpha, 2]: la reducción a dos parámetros.
Minimizar cost(d) = d + (L-d) sqrt(1 - eps e^d) en d en [0, min(L, ln(1/eps))], L = b - a, eps = e^a (2 - m2).
¿El mínimo está en un extremo?"""
import numpy as np
for L in (0.1, 0.5, 1, 2, 3, 5):
    for eps in (0.01, 0.05, 0.1, 0.3, 0.5, 0.8, 0.95):
        D = min(L, np.log(1 / eps))
        d = np.linspace(0, D, 20001)
        c = d + (L - d) * np.sqrt(np.maximum(0, 1 - eps * np.exp(d)))
        i = c.argmin()
        print(f"L={L} eps={eps} D={D:.4f} argmin d={d[i]:.4f} cost={c[i]:.5f} c(0)={c[0]:.5f} c(D)={c[-1]:.5f}"
              + ("  INTERIOR" if 0 < i < len(d) - 1 else ""))

# Familia completa de puntos extremos: N = 1 en [0,d1), v en [d1,d2), 0 después (d2 = inf permitido).
print("\nComparación con la familia de tres parámetros (d2 finito):")
def tres(L, eps):
    th = 1 - eps
    best = np.inf
    for d1 in np.linspace(0, L, 201):
        for d2 in list(np.linspace(d1, L, 101)) + [np.inf]:
            # Q = 1 - e^{-d1} + v^2 (e^{-d1} - e^{-d2}) >= th
            A = np.exp(-d1) - (0 if d2 == np.inf else np.exp(-d2))
            need = th - (1 - np.exp(-d1))
            if need <= 0: v = 0.0
            elif A <= 0 or need > A: continue
            else: v = np.sqrt(need / A)
            cost = d1 + v * (min(d2, L) - d1)
            best = min(best, cost)
    return best
for L in (1, 2, 3):
    for eps in (0.01, 0.1, 0.3):
        D = min(L, np.log(1 / eps)); d = np.linspace(0, D, 20001)
        c2 = (d + (L - d) * np.sqrt(np.maximum(0, 1 - eps * np.exp(d)))).min()
        print(f"L={L} eps={eps} dos parámetros={c2:.5f} tres parámetros={tres(L, eps):.5f}")
