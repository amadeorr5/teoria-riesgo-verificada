"""R4 (iii), n = 2: masa atómica máxima en c, exacta en racionales, para densidades escalonadas.
m(G1,G2,c) = ∫_0^c min(g1(x), g2(c-x)) dx. Busca F de dos escalones y a con m(aF,bF,c) > m(F,F,c)."""
from fractions import Fraction as Fr
import itertools

def step(levels, cuts, scale):
    # densidad de scale*Z: lista de (lo, hi, valor)
    return [(cuts[k]*scale, cuts[k+1]*scale, levels[k]/scale) for k in range(len(levels))]

def val(pieces, x):
    for lo, hi, v in pieces:
        if lo <= x < hi: return v
    return Fr(0)

def m(p1, p2, c):
    pts = {Fr(0), c}
    for lo, hi, _ in p1: pts |= {lo, hi}
    for lo, hi, _ in p2: pts |= {c-lo, c-hi}
    pts = sorted(t for t in pts if 0 <= t <= c)
    tot = Fr(0)
    for u, v in zip(pts, pts[1:]):
        mid = (u+v)/2
        tot += (v-u)*min(val(p1, mid), val(p2, c-mid))
    return tot

def F2(alpha, s):
    beta = (1 - alpha*s)/(1 - s)
    return [alpha, beta], [Fr(0), s, Fr(1)]

if __name__ == '__main__':
    best = []
    D = 12
    for sn in range(1, D):
        s = Fr(sn, D)
        for an in range(D+1, 4*D):
            alpha = Fr(an, D)
            if alpha*s >= 1: continue
            lv, cu = F2(alpha, s)
            if lv[1] < 0 or lv[1] >= alpha: continue
            R = step(lv, cu, 1)
            for pa in range(1, D):
                a = Fr(pa, D); b = 2 - a
                L1, L2 = step(lv, cu, a), step(lv, cu, b)
                for cn in range(1, 2*D):
                    c = Fr(cn, D)
                    d = m(L1, L2, c) - m(R, R, c)
                    if d > 0: best.append((d, s, alpha, lv[1], a, c, m(L1, L2, c), m(R, R, c)))
    best.sort(key=lambda r: -r[0])
    print(len(best))
    for r in best[:12]: print([str(x) for x in r])
    # el más "limpio": denominadores chicos
    best.sort(key=lambda r: max(x.denominator for x in r[1:6]))
    for r in best[:12]: print('limpio', [str(x) for x in r])
