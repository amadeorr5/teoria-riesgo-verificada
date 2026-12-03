# Proyecto 02, a2_bases.md: recursión "pieza (T) + resto" para (A2-3), versión 2.
# Instancia (A2-3): U_A, U_B, W = lam U_a + (1-lam) U_b (0 <= a < b), suma M.
# Movida: una pieza (U_n entera, Unif J con J segmento en un extremo de [0..m], parte de W) con peso theta,
#   JM con suma M por (T) desplazado. Partes de W (cada una deja el resto de W uniforme):
#     ('a')   theta = lam,        parte U_a = [0..a],     resto U_b;
#     ('b')   theta = 1 - lam,    parte U_b = [0..b],     resto U_a;
#     ('blq') theta = omega = t/(b+1), parte Unif[a+1..b], resto U_a.   (nueva respecto de a2_02)
# El resto es (U_n, Q, U_w') con Q = (U_m - theta Unif J)/(1 - theta). Se normaliza Q: se recortan los ceros
# de los extremos (desplazando M) y, si es creciente, se refleja la terna entera. Si Q es uniforme, el resto
# es (T); si es una mezcla de dos uniformes anidadas, es otra (A2-3). (a2_02 no aceptaba el caso Q uniforme
# en un subintervalo, que es justo el que termina en (T).)
import sys
from fractions import Fraction as Fr
from functools import lru_cache
sys.setrecursionlimit(10000)

def tri(p, q, r):
    return (p + q + r) % 2 == 0 and p <= q + r and q <= p + r and r <= p + q

def normalizar(Q, M):
    """Q: tupla de Fraction en {0..m}. Recorta ceros en los extremos (el corte de abajo baja M).
    Devuelve (tipo, datos, M, reflejar) o None."""
    lo = 0
    while Q[lo] == 0: lo += 1
    hi = len(Q) - 1
    while Q[hi] == 0: hi -= 1
    P = Q[lo:hi + 1]; M2 = M - lo
    if all(x == P[0] for x in P): return ('U', len(P) - 1, M2, False)
    for refl, R in ((False, P), (True, P[::-1])):
        niv = []
        for x in R:
            if niv and niv[-1][0] == x: niv[-1][1] += 1
            else: niv.append([x, 1])
        if len(niv) == 2 and niv[0][0] > niv[1][0]:
            a = niv[0][1] - 1; b = len(R) - 1
            lam = 1 - niv[1][0] * (b + 1)
            return ('mix', (a, b, lam), M2, refl)
    return None

def valida(A, B, a, b, lam, M):
    d = b - a
    t = (1 - lam) * d
    if t.denominator != 1: return False
    t = int(t)
    return 1 <= t <= d - 1 and A + B + a + t == 2 * M and max(A, B, b) <= M <= min(A + B, A + b, B + b)

@lru_cache(maxsize=None)
def resolver(A, B, a, b, lam, M, prof=0):
    if prof > 80: return None
    t = int((1 - lam) * (b - a))
    omega = Fr(t, b + 1)
    partes = [('a', lam, 0, a, b), ('b', 1 - lam, 0, b, a), ('blq', omega, a + 1, b - a - 1, a)]
    for (n, m) in ((A, B), (B, A)):
        for (nom, theta, w0, wl, wresto) in partes:
            for q in range(0, m + 1):
                if theta / (q + 1) > Fr(1, m + 1): continue
                for J0 in (0, m - q):
                    if not tri(n, q, wl): continue
                    if 2 * (J0 + w0) + n + q + wl != 2 * M: continue
                    Q = tuple((Fr(1, m + 1) - (theta / (q + 1) if J0 <= v <= J0 + q else 0)) / (1 - theta)
                              for v in range(m + 1))
                    r = normalizar(Q, M)
                    if r is None: continue
                    tipo, datos, M2, refl = r
                    paso = (nom, n, m, (J0, J0 + q), theta)
                    if tipo == 'U':
                        k = datos
                        Mt = (n + k + wresto) - M2 if refl else M2
                        if tri(n, k, wresto) and 2 * M2 == n + k + wresto:
                            return [paso, ('T', n, k, wresto, M2)]
                        continue
                    a2, b2, lam2 = datos
                    M3 = (n + b2 + wresto) - M2 if refl else M2
                    if not valida(n, wresto, a2, b2, lam2, M3): continue
                    sub = resolver(min(n, wresto), max(n, wresto), a2, b2, lam2, M3, prof + 1)
                    if sub is not None:
                        return [paso, ('refl' if refl else 'mix', n, wresto, a2, b2, lam2, M3)] + sub
    return None

if __name__ == '__main__':
    N, Nb = int(sys.argv[1]), int(sys.argv[2])
    tot = ok = 0; malos = []; largo = 0
    for B in range(N + 1):
        for A in range(B + 1):
            for b in range(1, Nb + 1):
                for a in range(b):
                    for t in range(1, b - a):
                        if (A + B + a + t) % 2: continue
                        M = (A + B + a + t) // 2
                        if not (max(A, B, b) <= M <= min(A + B, A + b, B + b)): continue
                        tot += 1
                        r = resolver(A, B, a, b, Fr(b - a - t, b - a), M)
                        if r is None: malos.append((A, B, a, b, t, M))
                        else: ok += 1; largo = max(largo, len(r))
    print(f'N={N}, Nb={Nb}: casos (A2-3) = {tot}; con cadena = {ok}; largo máx = {largo}')
    for m in malos[:25]: print('  sin cadena:', m)
