"""R4 (iii), n = 3: como exp05 pero con átomos en c ≤ 2.5 (lejos del borde superior, donde la red
introduce artefactos) y comparando K = 8 y K = 16. Familias escalonadas empinadas."""
import numpy as np, sys
sys.path.insert(0, '.')
from exp05_n3_reticulado import cellmass_fn, maxatom

def stepcdf(alpha, s):
    beta = (1 - alpha * s) / (1 - s)
    return lambda x: alpha * min(max(x, 0), s) + beta * max(min(x, 1) - s, 0)

fams = {'U2': lambda x: np.sqrt(min(max(x, 0.0), 1.0)),
        'esc(2,1/4)': stepcdf(2, 0.25), 'esc(3,1/4)': stepcdf(3, 0.25), 'esc(2.5,1/3)': stepcdf(2.5, 1/3)}
lams = [(1/6, 1/3, 1/2), (0.5, 0.5, 0.0), (1/3, 2/3, 0.0), (0.25, 0.25, 0.5), (1/12, 1/12, 5/6)]
for name, F in fams.items():
    for lam in lams:
        out = []
        for K in (8, 16):
            h = 1 / K; M = int(round(3 * max(1, 3 * max(lam)) * K)) + 1
            mR = [cellmass_fn(F, 1.0, M, h)] * 3; mL = [cellmass_fn(F, 3 * l, M, h) for l in lam]
            best = (-9, None)
            for s in range(0, int(2.5 * K)):
                d = maxatom(mL, s) - maxatom(mR, s)
                if d > best[0]: best = (d, (s + 1.5) * h)
            out.append(best)
        print(name, [round(l, 3) for l in lam], ' K=8: dif %.4f c=%.3f' % out[0], ' K=16: dif %.4f c=%.3f' % out[1], flush=True)
