"""car06: f = (x - t)_+ con F en {-1,0,1}, P(+1)=al/n, P(-1)=be/n. Los acoplamientos intercambiables son mezclas
de configuraciones (a,b) (a unos, b menos unos) con orden al azar; costo g(a,b) = E(H+ - H- - t)_+, H hipergeométrica
multivariada para un k-subconjunto. min sobre todos: envolvente convexa de g en (al,be). JM: sólo a-b = al-be."""
from fractions import Fraction as Fr
from math import comb
from scipy.optimize import linprog
import itertools, sys

def g(n, k, a, b, t):
    tot = 0
    for hp in range(0, min(a, k) + 1):
        for hm in range(0, min(b, k - hp) + 1):
            c = comb(a, hp) * comb(b, hm) * comb(n - a - b, k - hp - hm)
            tot += c * max(Fr(0), hp - hm - t)
    return tot / comb(n, k)

def env(n, k, al, be, t, jm):
    pts = [(a, b) for a in range(n + 1) for b in range(n + 1 - a) if (not jm or a - b == al - be)]
    c = [float(g(n, k, a, b, t)) for a, b in pts]
    A = [[1] * len(pts), [a for a, b in pts], [b for a, b in pts]]
    r = linprog(c, A_eq=A, b_eq=[1, al, be], bounds=(0, None), method='highs')
    sup = [(pts[i], round(x, 4)) for i, x in enumerate(r.x) if x > 1e-9]
    return r.fun, sup

if __name__ == "__main__":
 for n in range(4, 9):
    for k in range(2, n - 1):
        mejor = None
        for al in range(1, n):
            for be in range(1, n - al + 1):
                for t2 in range(-2 * k, 2 * k + 1):
                    t = Fr(t2, 2)
                    va, sa = env(n, k, al, be, t, False); vj, sj = env(n, k, al, be, t, True)
                    if vj - va > 1e-9 and (mejor is None or vj - va > mejor[0]):
                        mejor = (vj - va, al, be, t, va, sa, vj, sj)
        print(n, k, mejor and (round(mejor[0], 5), mejor[1:4], mejor[5], mejor[7]), flush=True)
