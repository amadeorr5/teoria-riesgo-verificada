# exp01 (2026-12-03): peor caso de RVaR_{a,b} bajo DFR con media 1.
# Representacion: X = g(Y), Y ~ Exp(1), g = Lambda^{-1} convexa, no decreciente, g(0)=0.
# Cono generado por g_c(y) = (y-c)_+, c >= 0.  E g_c(Y) = e^{-c}.
# Formula conjeturada/probada: sup = max_{c in [0, y_a]} e^c (kappa - c), kappa = RVaR_{a,b}(Exp(1)).
import numpy as np

def yq(u): return -np.log1p(-u)

def R_gc(c, a, b):  # RVaR_{a,b} de (Y-c)_+ (sin normalizar la media)
    ya, yb = yq(a), yq(b)
    lo = max(c, ya)
    if lo >= yb: return 0.0
    F = lambda y: -(y - c + 1) * np.exp(-y)  # primitiva de (y-c) e^{-y}
    return (F(yb) - F(lo)) / (b - a)

def kappa(a, b): return R_gc(0.0, a, b)

def formula(a, b):
    k, ya = kappa(a, b), yq(a)
    c = min(max(k - 1, 0.0), ya)
    return np.exp(c) * (k - c), c

if __name__ == '__main__':
    rng = np.random.default_rng(1)
    peor = 0.0
    for _ in range(2000):
        a = rng.uniform(0, 0.98); b = rng.uniform(a + 1e-3, 0.999)
        cs = np.linspace(0, yq(b) + 1, 20001)
        grid = max(np.exp(c) * R_gc(c, a, b) for c in cs[::20])
        f, c = formula(a, b)
        peor = max(peor, grid - f)
    print(f"max(grilla - formula) sobre 2000 pares (a,b): {peor:.2e} (<= ~0)")

    # casos limite: TVaR (b->1) y VaR (b->a)
    for a in [0.1, 0.5, 0.9, 0.99]:
        f, c = formula(a, 1 - 1e-12)
        print(f"TVaR a={a}: formula={f:.6f}  1/(1-a)={1/(1-a):.6f}")
    for a in [0.3, 0.5, 0.9]:
        f, c = formula(a, a + 1e-7)
        ya = yq(a)
        bm = ya if ya <= 1 else 1 / (np.e * (1 - a))
        print(f"VaR a={a}: formula={f:.6f}  Barlow-Marshall={bm:.6f}")
    for (a, b) in [(0.0, 0.5), (0.5, 0.9), (0.9, 0.99), (0.95, 0.975)]:
        f, c = formula(a, b)
        print(f"RVaR({a},{b}): sup={f:.6f} en c*={c:.4f} (p = e^-c = {np.exp(-c):.4f}); Exp(1) da {kappa(a,b):.6f}")

    # control: DFR al azar (g convexa a trozos con g(0)=0) normalizadas a media 1
    viol = 0
    for _ in range(3000):
        a = rng.uniform(0, 0.95); b = rng.uniform(a + 0.01, 0.995)
        cs = np.sort(rng.uniform(0, 6, 4)); th = rng.exponential(1, 4)
        mean = np.sum(th * np.exp(-cs))
        val = sum(t * R_gc(c, a, b) for t, c in zip(th, cs)) / mean
        if val > formula(a, b)[0] + 1e-12: viol += 1
    print(f"violaciones con 3000 g convexas al azar: {viol}")
