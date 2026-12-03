"""exp14c: control independiente del óptimo de exp14b en (0.9, 0.99): g evaluada directamente,
integrales con scipy.quad (sin la fórmula por tramos), superaditividad en pares al azar,
y RVaR empírico por cuantiles de una muestra grande."""
import numpy as np
from scipy.integrate import quad
al, be = 0.9, 0.99
a, b = -np.log(1 - al), -np.log(1 - be)
c, t = 1.06177103, 1.31986643
V = c + t
def g(y):
    if y < a: return 0.0
    J = int(y / a + 1e-12)
    return max(min(j * (c - a) + y, j * V) for j in range(1, J + 1))
pts = sorted({j * a for j in range(1, 20)} | {j * (a + t) for j in range(1, 20)})
rv = quad(lambda y: g(y) * np.exp(-y), a, b, points=[p for p in pts if a < p < b], limit=500)[0] / (be - al)
me = sum(quad(lambda y: g(y) * np.exp(-y), lo, hi, limit=500)[0] for lo, hi in zip([0] + pts[:-1], pts)) \
     + quad(lambda y: g(y) * np.exp(-y), pts[-1], 80, limit=500)[0]
print(f"quad: RVaR={rv:.8f} media={me:.8f} cociente={rv/me:.8f}")
rng = np.random.default_rng(1)
peor = min(g(y1 + y2) - g(y1) - g(y2) for y1, y2 in rng.uniform(0, 25, size=(200000, 2)))
print(f"superaditividad en 2e5 pares al azar de [0,25]^2: min g(y1+y2)-g(y1)-g(y2) = {peor:.3e}")
Y = rng.exponential(size=4_000_000)
X = np.array([g(y) for y in Y]) / me
Xs = np.sort(X); n = len(Xs)
emp = Xs[int(al * n):int(be * n)].mean()
print(f"Monte Carlo (4e6): media={X.mean():.5f}  RVaR empírico={emp:.5f}")
