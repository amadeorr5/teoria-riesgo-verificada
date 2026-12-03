"""exp04: el esquema del propio paper (Sec. 5.3): se cambia solo X2 por una dispersion X~2 con la misma media,
X1 independiente y sin cambiar. Aca X~2 conserva el minimo y el maximo de X2, asi que S y S~ comparten
minimo y maximo y el Teorema 2 predice que la conclusion falla para los dos participantes.
sigma1 = 1, sigma2 = 2: h2(s) = sqrt(a s + a^2/4) - a/2."""
import mpmath as mp
from itertools import product
mp.mp.dps = 40
def h2(s, a): return mp.sqrt(a*s + a*a/4) - a/2
def conv(d1, d2):
    out = {}
    for (x, p), (y, q) in product(d1.items(), d2.items()):
        out[x+y] = out.get(x+y, 0) + p*q
    return out
X1  = {1: mp.mpf(1)/2, 3: mp.mpf(1)/2}
X2  = {1: mp.mpf(1)/4, 2: mp.mpf(1)/2, 3: mp.mpf(1)/4}
X2t = {1: mp.mpf(1)/2, 3: mp.mpf(1)/2}
S, St = conv(X1, X2), conv(X1, X2t)
EX2 = sum(x*p for x, p in X2.items())
def solve_a(d):
    lo, hi = mp.mpf('1e-10'), mp.mpf('1e10')
    for _ in range(300):
        mid = mp.sqrt(lo*hi)
        if sum(p*h2(s, mid) for s, p in d.items()) < EX2: lo = mid
        else: hi = mid
    return mp.sqrt(lo*hi)
a, at = solve_a(S), solve_a(St)
print('S  =', {k: mp.nstr(v, 4) for k, v in sorted(S.items())})
print('S~ =', {k: mp.nstr(v, 4) for k, v in sorted(St.items())})
print('a =', mp.nstr(a, 15), ' a~ =', mp.nstr(at, 15))
m, M = min(S), max(S)
print('participante 2: min h2(S) = %s  <  min h2~(S~) = %s' % (mp.nstr(h2(m, a), 15), mp.nstr(h2(m, at), 15)))
print('participante 1: max h1(S) = %s  >  max h1~(S~) = %s' % (mp.nstr(M-h2(M, a), 15), mp.nstr(M-h2(M, at), 15)))
