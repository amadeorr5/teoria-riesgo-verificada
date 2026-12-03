"""exp08: max de H'/(λ s) sobre todo λ ∈ (0, x] (grilla geométrica cerca de 0 y uniforme cerca de x)."""
from mpmath import mp, mpf
mp.dps = 50
from exp06_derivada_H import rs, Hp
for x in [1, 2, 3, 4, 6, 10, 20, 50, 100, 300, 1000, 3000]:
    ls = [mpf(x) * mpf(10) ** (-6 + 6 * mpf(i) / 200) for i in range(201)] + [mpf(x) * i / 400 for i in range(1, 401)]
    best = (mpf(-10) ** 9, None)
    for l in ls:
        r, s, *_ = rs(l, x)
        q = Hp(l, x) / (l * s)
        if q > best[0]: best = (q, float(l / x))
    print(f"x={x}: max H'/(λ s) = {mp.nstr(best[0], 6)} en λ/x = {best[1]:.4g}", flush=True)
