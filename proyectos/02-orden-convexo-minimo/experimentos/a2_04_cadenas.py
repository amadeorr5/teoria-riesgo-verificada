# Proyecto 02, a2_bases.md: cadenas "pieza (T) + resto" en la clase ampliada.
# Clase E2: ternas (P1, P2, P3) con suma M, cada P_i uniforme o "escalón monótono de dos niveles"
# (mezcla anidada lam U_a + (1-lam) U_b, o su reflejo), soportes desde 0 (los corrimientos van a M).
# Movida: pieza (Unif I1, Unif I2, Unif I3), con cada I_i un segmento extremo de [0..L_i] (o entero),
# (T)-válida con suma M (triángulo de largos, paridad, centros), y peso theta tal que los tres restos
# (P_i - theta Unif I_i)/(1 - theta) siguen en E2. Termina cuando la terna es de uniformes ((T)).
# Con --anillo: sólo piezas con una coordenada fija en un extremo (las otras dos antítonas).
# Exacto en Fraction. Búsqueda en profundidad con memo de fracasos.
import sys
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import product
sys.setrecursionlimit(100000)

def tri(p, q, r): return (p + q + r) % 2 == 0 and p <= q + r and q <= p + r and r <= p + q

def recortar(P):
    lo = 0
    while P[lo] == 0: lo += 1
    hi = len(P) - 1
    while P[hi] == 0: hi -= 1
    return lo, P[lo:hi + 1]

def corridas(P):
    r = []
    for x in P:
        if r and r[-1][0] == x: r[-1][1] += 1
        else: r.append([x, 1])
    return r

def en_clase(P):
    return len(corridas(P)) <= 2

def segmentos(L):
    S = {(0, L)}
    for q in range(L):
        S.add((0, q)); S.add((L - q, L))
    return sorted(S)

def candidatos_theta(P, I):
    """Pesos theta en (0,1) donde el resto P - theta Unif I tiene un nivel nulo o junta dos niveles."""
    n = I[1] - I[0] + 1
    adentro = set(P[I[0]:I[1] + 1]); afuera = set(P[:I[0]] + P[I[1] + 1:])
    c = set()
    for x in adentro:
        c.add(x * n)                      # se anula
        for y in afuera:
            if x > y: c.add((x - y) * n)  # se iguala con un valor de afuera
        for y in adentro:
            pass
    return {t for t in c if 0 < t < 1}

def canon(Ps, M):
    return (tuple(sorted(Ps)), M)

FRACASO = set()
ANILLO = '--anillo' in sys.argv  # sólo piezas con una coordenada fija en un extremo
PASOS = {}

def resolver(Ps, M, prof=0):
    key = canon(Ps, M)
    if key in FRACASO: return None
    if key in PASOS: return PASOS[key]
    if all(len(corridas(P)) == 1 for P in Ps):
        L = [len(P) - 1 for P in Ps]
        res = [('T', tuple(L), M)] if tri(*L) and sum(L) == 2 * M else None
        if res is None: FRACASO.add(key)
        else: PASOS[key] = res
        return res
    if prof > 40:
        return None
    Ls = [len(P) - 1 for P in Ps]
    for Is in product(*[segmentos(L) for L in Ls]):
        ls = [I[1] - I[0] for I in Is]
        if not tri(*ls) or 2 * sum(I[0] for I in Is) + sum(ls) != 2 * M: continue
        if all(I == (0, L) for I, L in zip(Is, Ls)): continue
        if ANILLO and not any(I in ((0, 0), (L, L)) for I, L in zip(Is, Ls)): continue
        cands = set()
        for P, I in zip(Ps, Is): cands |= candidatos_theta(P, I)
        for th in sorted(cands, reverse=True):
            restos = []; Mr = M; ok = True
            for P, I in zip(Ps, Is):
                n = I[1] - I[0] + 1
                R = tuple((P[v] - (th / n if I[0] <= v <= I[1] else 0)) / (1 - th) for v in range(len(P)))
                if min(R) < 0 or not any(R): ok = False; break
                lo, R2 = recortar(R)
                if not en_clase(R2): ok = False; break
                restos.append(R2); Mr -= lo
            if not ok: continue
            sub = resolver(tuple(restos), Mr, prof + 1)
            if sub is not None:
                res = [('pieza', Is, th)] + sub
                PASOS[key] = res
                return res
    FRACASO.add(key)
    return None

def W(a, b, t):
    d = b - a; lam = Fr(d - t, d)
    return tuple((lam / (a + 1) if v <= a else 0) + (1 - lam) / (b + 1) for v in range(b + 1))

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
                        Ps = (tuple([Fr(1, A + 1)] * (A + 1)), tuple([Fr(1, B + 1)] * (B + 1)), W(a, b, t))
                        r = resolver(Ps, M)
                        if r is None: malos.append((A, B, a, b, t, M))
                        else: ok += 1; largo = max(largo, len(r))
    print(f'N={N}, Nb={Nb}: casos (A2-3) = {tot}; con cadena en la clase ampliada = {ok}; largo máx = {largo}')
    for m in malos[:25]: print('  sin cadena:', m)
