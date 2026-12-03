# Proyecto 02, triangulo_prueba.md: construccion EXPLICITA (sin LP) del acoplamiento de (T)
# y verificacion EXACTA (Fraction) de que es un acoplamiento valido.
#
# (T) par: U_A, U_B, U_C (U_k = Unif{0..k}), A+B+C par, max <= suma de los otros dos
#     => existe (X,Y,Z) con esas marginales y X+Y+Z = s = (A+B+C)/2.
# Parametros: A=b+c, B=c+a, C=a+b (ordenado A<=B<=C  <=>  c<=b<=a).
# Casos (ver triangulo_prueba.md):
#   c = 0          : pieza de borde (Polya).
#   a = b = c      : permutacion ciclica.
#   c < b          : caso S (picos de Z + 2 piezas de Polya + instancia menor (A,B,C-2)).
#   b = c = 1 < a  : mezcla de identidad y emparejamientos (formulacion por diferencias).
#   b = c >= 2, a > c : caso E (picos de Y y Z + X=c + 2 piezas de Polya + instancia (2c,n-2,n-2)).
# Uso: python tri_06_prueba_T.py NMAX [NMAX_IMPAR] [NMAX_N4]
import sys
from fractions import Fraction as Fr
from math import comb

def polya(p, q):
    """Acoplamiento de Polya de U_p y U_q: X+Y ~ U_{p+q}."""
    return {(x, y): Fr(comb(p, x) * comb(q, y), (p + q + 1) * comb(p + q, x + y))
            for x in range(p + 1) for y in range(q + 1)}

def borde(lo, L, s):
    """Pieza de borde: coordenada i ~ Unif{lo_i..lo_i+L_i}, la mayor longitud = suma de las otras dos,
    suma constante s. Devuelve dict triple -> peso (masa 1)."""
    k = max(range(3), key=lambda t: L[t])
    i, j = [t for t in range(3) if t != k]
    assert L[k] == L[i] + L[j], (lo, L)
    assert 2 * sum(lo) + sum(L) == 2 * s, (lo, L, s)
    out = {}
    for (u, v), w in polya(L[i], L[j]).items():
        t = [0, 0, 0]
        t[i] = lo[i] + u; t[j] = lo[j] + v; t[k] = s - t[i] - t[j]
        assert lo[k] <= t[k] <= lo[k] + L[k]
        out[tuple(t)] = out.get(tuple(t), 0) + w
    return out

def sumar(dest, pieza, peso, despl=(0, 0, 0)):
    if peso == 0: return
    assert peso > 0
    for t, w in pieza.items():
        u = (t[0] + despl[0], t[1] + despl[1], t[2] + despl[2])
        dest[u] = dest.get(u, 0) + peso * w

CACHE = {}

def T(A, B, C):
    """Acoplamiento para (U_A,U_B,U_C) en cualquier orden."""
    orden = sorted(range(3), key=lambda t: (A, B, C)[t])
    L = sorted((A, B, C))
    base = T_ord(*L)
    out = {}
    for t, w in base.items():
        u = [0, 0, 0]
        for pos, idx in enumerate(orden): u[idx] = t[pos]
        out[tuple(u)] = w
    return out

def T_ord(A, B, C):
    key = (A, B, C)
    if key in CACHE: return CACHE[key]
    assert A <= B <= C <= A + B and (A + B + C) % 2 == 0
    s = (A + B + C) // 2
    a, b, c = s - A, s - B, s - C          # A=b+c, B=c+a, C=a+b, c<=b<=a
    out = {}
    if c == 0:
        out = borde((0, 0, 0), (A, B, C), s)
    elif a == b == c:
        m = 2 * c + 1
        for i in range(m):
            y = (i + c) % m
            out[(i, y, s - i - y)] = Fr(1, m)
    elif c < b:
        # caso S
        d = (C + 1) * (c + 1)
        sumar(out, borde((b, a, 0), (c, c, 0), s), Fr(1, C + 1))          # Z = 0
        sumar(out, borde((0, 0, C), (c, c, 0), s), Fr(1, C + 1))          # Z = C
        if b - c - 1 > 0:
            sumar(out, borde((c + 1, 0, 1), (b - c - 2, B, C - 2), s), Fr(b - c - 1, d))
        if a - c - 1 > 0:
            sumar(out, borde((0, c + 1, 1), (A, a - c - 2, C - 2), s), Fr(a - c - 1, d))
        sumar(out, T(A, B, C - 2), 1 - Fr(C, d), (0, 0, 1))
    elif c == 1:
        # b = c = 1 < a: n = B = C = a+1, X = 1 - D, D = Y - Z', Z = n - Z'
        n = B
        perms = []
        ident = list(range(n + 1))
        m1 = ident[:]
        for k in range(0, n, 2): m1[k], m1[k + 1] = k + 1, k
        if (n + 1) % 2 == 0:
            perms = [(Fr(1, 3), ident), (Fr(2, 3), m1)]
        else:
            m2 = ident[:]
            for k in range(1, n, 2): m2[k], m2[k + 1] = k + 1, k
            perms = [(Fr(n - 2, 3 * n), ident), (Fr(n + 1, 3 * n), m1), (Fr(n + 1, 3 * n), m2)]
        for w, sig in perms:
            if w == 0: continue
            for y in range(n + 1):
                zp = sig[y]; z = n - zp; x = s - y - z
                t = (x, y, z)
                out[t] = out.get(t, 0) + w / (n + 1)
    else:
        # caso E: b = c >= 2, a > c ; A = 2c, n = B = C = a + c
        n = B
        e = Fr(1, c * (n + 1) + 2)
        sumar(out, borde((0, 1, n), (c - 1, c - 1, 0), s), c * e)          # Z = n
        sumar(out, borde((c + 1, a, 0), (c - 1, c - 1, 0), s), c * e)      # Z = 0
        sumar(out, borde((0, n, 1), (c - 1, 0, c - 1), s), c * e)          # Y = n
        sumar(out, borde((c + 1, 0, a), (c - 1, 0, c - 1), s), c * e)      # Y = 0
        sumar(out, borde((c, 0, 0), (0, n, n), s), 2 * e)                  # X = c
        if a - c - 1 > 0:
            sumar(out, borde((0, c + 1, 1), (A, a - c - 2, n - 2), s), (a - c - 1) * e)
            sumar(out, borde((0, 1, c + 1), (A, n - 2, a - c - 2), s), (a - c - 1) * e)
        sumar(out, T(A, n - 2, n - 2), (a * c - 2 * a + c * c - c + 2) * e, (0, 1, 1))
    CACHE[key] = out
    return out

def verificar(acop, longs, sumas):
    for t, w in acop.items():
        if w < 0: return 'peso negativo'
        if sum(t) not in sumas: return 'suma %s' % (t,)
        for i, L in enumerate(longs):
            if not 0 <= t[i] <= L: return 'fuera de rango'
    for i, L in enumerate(longs):
        marg = [Fr(0)] * (L + 1)
        for t, w in acop.items(): marg[t[i]] += w
        if any(m != Fr(1, L + 1) for m in marg): return 'marginal %d' % i
    return None

def impar(A, B, C):
    """(T) impar: A+B+C impar, A<=B<=C<=A+B+1. Desde (A+1,B,C) par, partiendo U_{A+1} = U_A (+) U_1
    con la condicional de Polya: P(E=1 | X'=x') = x'/(A+1)."""
    base = T(A + 1, B, C)
    out = {}
    for (xp, y, z), w in base.items():
        for eps, pe in ((1, Fr(xp, A + 1)), (0, 1 - Fr(xp, A + 1))):
            if pe == 0: continue
            t = (xp - eps, y, z)
            out[t] = out.get(t, 0) + w * pe
    return out

def n4(ls):
    """n = 4: fusionar las dos menores con Polya, resolver (T) para la terna, partir por la condicional."""
    ls = sorted(ls)
    l1, l2, l3, l4 = ls
    base = T(l1 + l2, l3, l4)
    out = {}
    for (m, y, z), w in base.items():
        # condicional de Polya: P(X1=u | X1+X2=m) = C(l1,u)C(l2,m-u)/C(l1+l2,m)
        for u in range(max(0, m - l2), min(l1, m) + 1):
            pu = Fr(comb(l1, u) * comb(l2, m - u), comb(l1 + l2, m))
            t = (u, m - u, y, z)
            out[t] = out.get(t, 0) + w * pu
    return out, ls

if __name__ == '__main__':
    NMAX = int(sys.argv[1])
    NI = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    N4 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    cnt = {'total': 0, 'S': 0, 'E': 0, 'E1': 0, 'cic': 0, 'borde': 0}
    malos = []
    # orden por longitud total creciente; se libera la cache de niveles viejos
    for tot in range(0, 3 * NMAX + 1, 2):
        for k in [k for k in CACHE if sum(k) < tot - 2 and max(k) > NI + 1]: del CACHE[k]
        for C in range(0, NMAX + 1):
            for B in range(0, C + 1):
                A = tot - B - C
                if not (0 <= A <= B and C <= A + B): continue
                s = tot // 2; a, b, c = s - A, s - B, s - C
                tipo = 'borde' if c == 0 else 'cic' if a == b == c else 'S' if c < b else 'E1' if c == 1 else 'E'
                cnt[tipo] += 1; cnt['total'] += 1
                r = verificar(T_ord(A, B, C), (A, B, C), {s})
                if r: malos.append((A, B, C, r))
    print('(T) par, A<=B<=C<=%d:' % NMAX, cnt, 'fallas:', len(malos), malos[:5])
    if NI:
        tot_i = 0; malos_i = []
        for C in range(0, NI + 1):
            for B in range(0, C + 1):
                for A in range(0, B + 1):
                    if (A + B + C) % 2 == 1 and C <= A + B + 1:
                        tot_i += 1
                        m2 = A + B + C  # sumas posibles m-1/2, m+1/2 con m=(A+B+C)/2
                        r = verificar(impar(A, B, C), (A, B, C), {(m2 - 1) // 2, (m2 + 1) // 2})
                        if r: malos_i.append((A, B, C, r))
        print('(T) impar, C<=%d:' % NI, tot_i, 'ternas, fallas:', len(malos_i), malos_i[:5])
    if N4:
        tot4 = 0; malos4 = []
        for l4 in range(0, N4 + 1):
            for l3 in range(0, l4 + 1):
                for l2 in range(0, l3 + 1):
                    for l1 in range(0, l2 + 1):
                        if (l1 + l2 + l3 + l4) % 2 == 0 and l4 <= l1 + l2 + l3:
                            tot4 += 1
                            acop, ls = n4((l1, l2, l3, l4))
                            r = verificar(acop, ls, {(l1 + l2 + l3 + l4) // 2})
                            if r: malos4.append((ls, r))
        print('n = 4, l4<=%d:' % N4, tot4, 'familias, fallas:', len(malos4), malos4[:5])
