"""R4 (iii), n = 2: busca F con densidad decreciente escalonada en [0,1] y a + b = 2
con masa atómica máxima de D_2(aF, bF) mayor que la de D_2(F, F).
Masa máxima de {X+Y=c}: ∫ min(g1(x), g2(c-x)) dx (la parte sobrante se acopla libre)."""
import numpy as np
rng = np.random.default_rng(1)
N = 4000  # grilla para la integral

def dens(levels, cuts):
    # densidad decreciente escalonada: levels[k] en [cuts[k], cuts[k+1])
    def f(x):
        x = np.asarray(x); out = np.zeros_like(x, dtype=float)
        for k in range(len(levels)):
            out += np.where((x >= cuts[k]) & (x < cuts[k+1]), levels[k], 0.0)
        return out
    return f

def maxatom(f1, s1, f2, s2, cs):
    best = (0, None)
    for c in cs:
        x = np.linspace(0, c, N, endpoint=False) + c/(2*N)
        v = np.minimum(f1(x/s1)/s1, f2((c-x)/s2)/s2).sum() * c / N
        if v > best[0]: best = (v, c)
    return best

res = []
for trial in range(3000):
    k = rng.integers(1, 4)
    cuts = np.concatenate([[0], np.sort(rng.uniform(0, 1, k-1)), [1]])
    lv = np.sort(rng.uniform(0, 1, k))[::-1]
    lv = lv / np.sum(lv * np.diff(cuts))
    f = dens(lv, cuts)
    a = rng.uniform(0.05, 1.0); b = 2 - a
    cs = np.linspace(0.05, 2.0, 120)
    mR, cR = maxatom(f, 1, f, 1, cs)
    mL, cL = maxatom(f, a, f, b, np.linspace(0.05, 2*1.0+0.0, 160)*1.0 + 0*cs[0])
    res.append((mL - mR, a, cuts.round(3).tolist(), lv.round(3).tolist(), mL, mR, cL, cR))
res.sort(key=lambda r: -r[0])
for r in res[:8]: print(r)
