"""exp01: forma algebraica de la Conjetura 4.2 de Liu–Xia (corregida). Con x = k-1, a = P(Y<=k-1), b = P(Y>=k) = 1-a,
m = P(Y=k-1), Y ~ Poisson(λ):
   C1- > C1+   <=>   G := [(x-λ)(x+λ) + x] a b - λ m [x a - λ b] > 0.
(1) chequea la equivalencia contra la forma de lx.py; (2) mapa de G/(ab) para k >= λ+1 y para k = ceil(λ)."""
import numpy as np
from scipy.special import pdtr, pdtrc
from scipy.stats import poisson
from mpmath import mp, mpf, gammainc

def gap_lx(l, k):  # forma del radar (lx.py), en mpmath
    mp.dps = 30
    l = mpf(l)
    F = lambda n: gammainc(n + 1, l, mp.inf, regularized=True) if n >= 0 else mpf(0)
    Fb = lambda n: mpf(1) if n <= 0 else gammainc(n, 0, l, regularized=True)
    return k * Fb(k + 1) / (l * Fb(k)) - l * F(k - 2) / ((k - 1) * F(k - 1))

def G(l, k):
    x = k - 1
    a = pdtr(k - 1, l); b = pdtrc(k - 1, l); m = poisson.pmf(k - 1, l)
    return ((x - l) * (x + l) + x) * a * b - l * m * (x * a - l * b), a * b

# (1) signo igual
rng = np.random.default_rng(0); mal = 0
for _ in range(300):
    l = rng.uniform(0.05, 60); k = int(np.ceil(l)) + int(rng.integers(0, 6))
    if k < 2: continue
    g1 = float(gap_lx(l, k)); g2 = G(l, k)[0]
    if abs(g1) > 1e-9 and np.sign(g1) != np.sign(g2): mal += 1
print("signos distintos entre la forma de lx.py y G:", mal, "de 300")
# (2) mapa
for kmin_label, off in [("k = ceil(λ)+j, j>=1 (k >= λ+1)", 1)]:
    peor = (np.inf, None)
    for l in np.arange(0.01, 200, 0.01):
        k0 = int(np.floor(l)) + 1  # menor entero >= λ+1 ... ajustar
        k0 = int(np.ceil(l + 1))
        for k in range(max(k0, 2), k0 + 40):
            g, ab = G(l, k)
            r = g / ab
            if r < peor[0]: peor = (r, (round(l, 2), k))
    print(kmin_label, "min G/(ab) =", peor)
# por λ grande en k = λ+1 exacto (λ entero) y G/(ab) * 1, escala
for l in [1, 2, 5, 10, 50, 100, 1000, 10000]:
    g, ab = G(float(l), l + 1)
    print(f"λ={l}, k=λ+1: G/(ab) = {g/ab:.5f}")
for l in [1.5, 10.3, 100.3, 1000.3, 10000.3]:
    k = int(np.ceil(l + 1)); g, ab = G(l, k)
    print(f"λ={l}, k={k}: G/(ab) = {g/ab:.5f}")
