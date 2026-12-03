"""R4 (iii): ¿el contraejemplo sobrevive con densidades estrictamente decrecientes y continuas?
Densidad potencia f(x) = (1-p) x^{-p} en (0,1] (F(x) = x^{1-p}) y exponencial truncada.
Masa atómica máxima en c: m = ∫_0^c min(g1(x), g2(c-x)) dx (mpmath, con los cortes explícitos)."""
import mpmath as mp
mp.mp.dps = 30

def m(g1, g2, c, brk):
    pts = sorted(set([mp.mpf(0), c] + [t for t in brk if 0 < t < c]))
    return sum(mp.quad(lambda x: min(g1(x), g2(c - x)), [u, v]) for u, v in zip(pts, pts[1:]))

def scaled(f, s):
    return lambda x: f(x / s) / s if 0 < x < s else mp.mpf(0)

def caso(nombre, f, a, c, brk):
    b = 2 - a
    L = m(scaled(f, a), scaled(f, b), c, brk + [a, b, c - a, c - b])
    R = m(f, lambda y: f(y) if 0 < y < 1 else mp.mpf(0), c, brk + [mp.mpf(1), c - 1])
    print(nombre, 'a =', a, 'c =', c, ' izq =', mp.nstr(L, 12), ' der =', mp.nstr(R, 12), ' dif =', mp.nstr(L - R, 6))
    return L - R

for p in [mp.mpf(1)/4, mp.mpf(1)/2, mp.mpf(3)/4]:
    f = lambda x, p=p: (1 - p) * x ** (-p) if 0 < x < 1 else mp.mpf(0)
    for a in [mp.mpf(1)/4, mp.mpf(1)/2, mp.mpf(3)/4]:
        for c in [mp.mpf(1)/4, mp.mpf(1)/2, mp.mpf(3)/4, mp.mpf(1)]:
            caso('potencia p=%s' % mp.nstr(p, 3), f, a, c, [])
for k in [2, 5, 10]:
    Z = 1 - mp.e ** (-k)
    f = lambda x, k=k, Z=Z: k * mp.e ** (-k * x) / Z if 0 <= x < 1 else mp.mpf(0)
    for a in [mp.mpf(1)/4, mp.mpf(1)/2]:
        for c in [mp.mpf(1)/4, mp.mpf(1)/2, mp.mpf(3)/4]:
            caso('exp trunc k=%d' % k, f, a, c, [])
