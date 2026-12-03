"""Revision independiente de triangulo_prueba.md (proyecto 02, commit d12de9c).

Implementa la construccion de (T) desde el texto de triangulo_prueba.md (§2, §4-§6),
sin mirar tri_06_prueba_T.py. Todo en Fraction. Ademas de las marginales finales,
verifica las marginales y la suma de CADA pieza tal como las afirma el texto.

Revision asistida por IA (agente independiente). Trabajo de Amadeo Rodriguez Ribas
(FCE-UBA, ORCID 0009-0006-9363-9605).

Uso: python revision_triangulo_prueba.py CMAX_PAR CMAX_IMPAR LMAX_N4 LMAX_N5
"""
import sys, random, itertools
from fractions import Fraction as Fr
from math import comb
from functools import lru_cache
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")
sys.setrecursionlimit(10000)

CASOS = Counter()


def unif(lo, hi):
    """Ley uniforme en {lo..hi} como dict valor->prob."""
    n = hi - lo + 1
    return {v: Fr(1, n) for v in range(lo, hi + 1)}


def marg(ley, i):
    m = defaultdict(Fr)
    for pt, p in ley.items():
        m[pt[i]] += p
    return dict(m)


def chequear_pieza(ley, esperado, s, nombre):
    """esperado: lista de (lo, hi) por coordenada; s: suma constante."""
    tot = sum(ley.values())
    assert tot == 1, (nombre, tot)
    assert all(p >= 0 for p in ley.values()), nombre
    for pt in ley:
        assert sum(pt) == s, (nombre, pt, s)
    for i, (lo, hi) in enumerate(esperado):
        assert marg(ley, i) == unif(lo, hi), (nombre, i, lo, hi)


@lru_cache(maxsize=None)
def polya(p, q):
    """Lema P: pi(x,y) = C(p,x)C(q,y)/((p+q+1)C(p+q,x+y))."""
    return {(x, y): Fr(comb(p, x) * comb(q, y), (p + q + 1) * comb(p + q, x + y))
            for x in range(p + 1) for y in range(q + 1)}


def borde(los, Ls, s):
    """Corolario B: intervalos {l_i..l_i+L_i}, L_k = L_i+L_j, sum l + sum L/2 = s."""
    assert 2 * (sum(los)) + sum(Ls) == 2 * s, (los, Ls, s)
    k = max(range(3), key=lambda t: Ls[t])
    i, j = [t for t in range(3) if t != k]
    assert Ls[k] == Ls[i] + Ls[j], (los, Ls)
    ley = {}
    for (u, v), p in polya(Ls[i], Ls[j]).items():
        pt = [0, 0, 0]
        pt[i] = los[i] + u
        pt[j] = los[j] + v
        pt[k] = s - pt[i] - pt[j]
        ley[tuple(pt)] = ley.get(tuple(pt), 0) + p
    chequear_pieza(ley, [(los[t], los[t] + Ls[t]) for t in range(3)], s, "borde")
    return ley


def mezclar(piezas):
    """piezas: lista de (peso, ley). Lema 1."""
    ws = [w for w, _ in piezas]
    assert all(w >= 0 for w in ws), ws
    assert sum(ws) == 1, sum(ws)
    ley = defaultdict(Fr)
    for w, l in piezas:
        if w == 0:
            continue
        for pt, p in l.items():
            ley[pt] += w * p
    return dict(ley)


def desplazar(ley, d):
    return {tuple(x + e for x, e in zip(pt, d)): p for pt, p in ley.items()}


def tri(l):
    """(T, par) n=3 para longitudes sin ordenar; devuelve ley con suma sum(l)/2."""
    orden = sorted(range(3), key=lambda t: l[t])
    ley_ord = tri_ord(*[l[t] for t in orden])
    ley = {}
    for pt, p in ley_ord.items():
        q = [0, 0, 0]
        for pos, t in enumerate(orden):
            q[t] = pt[pos]
        ley[tuple(q)] = p
    return ley


@lru_cache(maxsize=None)
def tri_ord(A, B, C):
    assert 0 <= A <= B <= C and (A + B + C) % 2 == 0 and C <= A + B
    s = (A + B + C) // 2
    a, b, c = s - A, s - B, s - C
    assert a >= b >= c >= 0 and A == b + c and B == c + a and C == a + b
    if c == 0:
        CASOS["c0"] += 1
        ley = borde((0, 0, 0), (A, B, C), s)
    elif a == b == c:
        CASOS["cic"] += 1
        m = c
        ley = defaultdict(Fr)
        for i in range(2 * m + 1):
            x = i
            y = (i + m) % (2 * m + 1)
            ley[(x, y, 3 * m - x - y)] += Fr(1, 2 * m + 1)
        ley = dict(ley)
    elif c < b:
        CASOS["S"] += 1
        D = (C + 1) * (c + 1)
        piezas = []
        # P0: X en [b..b+c], Y = s-X en [a..a+c], Z = 0
        P0 = borde((b, a, 0), (c, c, 0), s)
        chequear_pieza(P0, [(b, b + c), (a, a + c), (0, 0)], s, "P0")
        piezas.append((Fr(1, C + 1), P0))
        P1 = borde((0, 0, C), (c, c, 0), s)
        chequear_pieza(P1, [(0, c), (0, c), (C, C)], s, "P1")
        piezas.append((Fr(1, C + 1), P1))
        w1 = Fr(b - c - 1, D)
        w2 = Fr(a - c - 1, D)
        w3 = 1 - Fr(C, D)
        if b - c - 1 > 0:
            Q1 = borde((c + 1, 0, 1), (b - c - 2, B, C - 2), s)
            chequear_pieza(Q1, [(c + 1, b - 1), (0, B), (1, C - 1)], s, "Q1")
            piezas.append((w1, Q1))
        else:
            assert w1 == 0
        if a - c - 1 > 0:
            Q2 = borde((0, c + 1, 1), (A, a - c - 2, C - 2), s)
            chequear_pieza(Q2, [(0, A), (c + 1, a - 1), (1, C - 1)], s, "Q2")
            piezas.append((w2, Q2))
        else:
            assert w2 == 0
        # instancia menor (A, B, C-2): parametros (a-1, b-1, c+1) >= 0
        assert a - 1 >= 0 and b - 1 >= 0
        R = desplazar(tri((A, B, C - 2)), (0, 0, 1))
        chequear_pieza(R, [(0, A), (0, B), (1, C - 1)], s, "R_S")
        piezas.append((w3, R))
        ley = mezclar(piezas)
    elif c == 1:  # b = c = 1 < a
        CASOS["E1"] += 1
        n = a + 1
        assert A == 2 and B == C == n and s == n + 1
        Id = list(range(n + 1))
        def empar(start):
            sg = list(range(n + 1))
            for t in range(start, n, 2):
                sg[t], sg[t + 1] = t + 1, t
            return sg
        M1, M2 = empar(0), empar(1)
        if (n + 1) % 2 == 0:
            perms = [(Fr(1, 3), Id), (Fr(2, 3), M1)]
        else:
            perms = [(Fr(n - 2, 3 * n), Id), (Fr(n + 1, 3 * n), M1), (Fr(n + 1, 3 * n), M2)]
        piezas = []
        for w, sg in perms:
            assert sorted(sg) == Id and all(abs(sg[y] - y) <= 1 for y in Id)
            pz = defaultdict(Fr)
            for y in Id:
                z = n - sg[y]
                pz[(s - y - z, y, z)] += Fr(1, n + 1)
            piezas.append((w, dict(pz)))
        ley = mezclar(piezas)
    else:  # 2 <= b = c < a
        CASOS["E"] += 1
        n = a + c
        assert b == c >= 2 and a > c and A == 2 * c and B == C == n and s == n + c
        e = Fr(1, c * (n + 1) + 2)
        piezas = []
        E1 = borde((0, 1, n), (c - 1, c - 1, 0), s)
        chequear_pieza(E1, [(0, c - 1), (1, c), (n, n)], s, "E1")
        E2 = borde((c + 1, a, 0), (c - 1, c - 1, 0), s)
        chequear_pieza(E2, [(c + 1, 2 * c), (a, n - 1), (0, 0)], s, "E2")
        E3 = borde((0, n, 1), (c - 1, 0, c - 1), s)
        chequear_pieza(E3, [(0, c - 1), (n, n), (1, c)], s, "E3")
        E4 = borde((c + 1, 0, a), (c - 1, 0, c - 1), s)
        chequear_pieza(E4, [(c + 1, 2 * c), (0, 0), (a, n - 1)], s, "E4")
        E5 = borde((c, 0, 0), (0, n, n), s)
        chequear_pieza(E5, [(c, c), (0, n), (0, n)], s, "E5")
        for P in (E1, E2, E3, E4):
            piezas.append((c * e, P))
        piezas.append((2 * e, E5))
        q = (a - c - 1) * e
        if a - c - 1 > 0:
            QY = borde((0, c + 1, 1), (2 * c, a - c - 2, n - 2), s)
            chequear_pieza(QY, [(0, 2 * c), (c + 1, a - 1), (1, n - 1)], s, "QY")
            QZ = borde((0, 1, c + 1), (2 * c, n - 2, a - c - 2), s)
            chequear_pieza(QZ, [(0, 2 * c), (1, n - 1), (c + 1, a - 1)], s, "QZ")
            piezas += [(q, QY), (q, QZ)]
        else:
            assert q == 0
        rho = (a * c - 2 * a + c * c - c + 2) * e
        assert a - 2 >= 0
        R = desplazar(tri((2 * c, n - 2, n - 2)), (0, 1, 1))
        chequear_pieza(R, [(0, 2 * c), (1, n - 1), (1, n - 1)], s, "R_E")
        piezas.append((rho, R))
        ley = mezclar(piezas)
    chequear_pieza(ley, [(0, A), (0, B), (0, C)], s, "final(%d,%d,%d)" % (A, B, C))
    return ley


def impar(A, B, C):
    """§6: (A+1,B,C) par y adelgazamiento X = X' - Bern(X'/(A+1))."""
    base = tri((A + 1, B, C))
    ley = defaultdict(Fr)
    for (x, y, z), p in base.items():
        pe = Fr(x, A + 1)
        if pe < 1:
            ley[(x, y, z)] += p * (1 - pe)
        if pe > 0:
            ley[(x - 1, y, z)] += p * pe
    ley = dict(ley)
    m2 = A + B + C  # 2m
    assert sum(ley.values()) == 1 and all(p >= 0 for p in ley.values())
    for pt in ley:
        assert 2 * sum(pt) in (m2 - 1, m2 + 1), pt
    for i, L in enumerate((A, B, C)):
        assert marg(ley, i) == unif(0, L)
    return ley


def general(ls):
    """§5: fusionar las dos mas chicas, pegar con la condicional de Polya."""
    n = len(ls)
    s2 = sum(ls)
    assert s2 % 2 == 0 and 2 * max(ls) <= s2
    if n == 1:
        assert ls[0] == 0
        return {(0,): Fr(1)}
    if n == 2:
        assert ls[0] == ls[1]
        return {(x, ls[0] - x): Fr(1, ls[0] + 1) for x in range(ls[0] + 1)}
    if n == 3:
        return tri(tuple(ls))
    orden = sorted(range(n), key=lambda t: ls[t])
    i1, i2 = orden[0], orden[1]
    resto = [t for t in range(n) if t not in (i1, i2)]
    l1, l2 = ls[i1], ls[i2]
    nuevo = [l1 + l2] + [ls[t] for t in resto]
    assert 2 * max(nuevo) <= sum(nuevo), (ls, nuevo)  # polígono tras fusion
    fus = general(nuevo)
    ley = defaultdict(Fr)
    for pt, p in fus.items():
        w = pt[0]
        for u in range(max(0, w - l2), min(l1, w) + 1):
            pc = Fr(comb(l1, u) * comb(l2, w - u), comb(l1 + l2, w))
            q = [0] * n
            q[i1], q[i2] = u, w - u
            for pos, t in enumerate(resto):
                q[t] = pt[pos + 1]
            ley[tuple(q)] += p * pc
    ley = dict(ley)
    s = s2 // 2
    assert sum(ley.values()) == 1
    for pt in ley:
        assert sum(pt) == s
    for i, L in enumerate(ls):
        assert marg(ley, i) == unif(0, L), (ls, i)
    return ley


def main():
    cpar, cimp, l4, l5 = map(int, sys.argv[1:5])
    # Lema P simbolico-exacto en una grilla
    for p in range(0, 9):
        for q in range(0, 9):
            pi = polya(p, q)
            assert sum(pi.values()) == 1
            assert marg(pi, 0) == unif(0, p) and marg(pi, 1) == unif(0, q)
            sm = defaultdict(Fr)
            for (x, y), v in pi.items():
                sm[x + y] += v
            assert dict(sm) == unif(0, p + q)
    print("Lema P: p,q <= 8 ok")
    # (T) par
    tot = 0
    for C in range(cpar + 1):
        for B in range(C + 1):
            for A in range(B + 1):
                if (A + B + C) % 2 == 0 and C <= A + B:
                    tri_ord(A, B, C)
                    tot += 1
    print("(T) par, A<=B<=C<=%d: %d ternas ok; casos (memo, incluye recursion):" % (cpar, tot), dict(CASOS))
    # (T) impar
    toti = 0
    for C in range(cimp + 1):
        for B in range(C + 1):
            for A in range(B + 1):
                if (A + B + C) % 2 == 1 and C <= A + B + 1:
                    impar(A, B, C)
                    toti += 1
    print("(T) impar, C<=%d: %d ternas ok" % (cimp, toti))
    # n = 4: todas; n = 5: todas con l <= l5
    tot4 = 0
    for ls in itertools.combinations_with_replacement(range(l4 + 1), 4):
        if sum(ls) % 2 == 0 and 2 * max(ls) <= sum(ls):
            general(list(ls)); tot4 += 1
    print("n=4, l<=%d: %d familias ok" % (l4, tot4))
    tot5 = 0
    for ls in itertools.combinations_with_replacement(range(l5 + 1), 5):
        if sum(ls) % 2 == 0 and 2 * max(ls) <= sum(ls):
            general(list(ls)); tot5 += 1
    print("n=5, l<=%d: %d familias ok" % (l5, tot5))
    # orden desordenado y n=6 al azar
    rnd = random.Random(20261203)
    k = 0
    while k < 30:
        n = rnd.choice([4, 5, 6])
        ls = [rnd.randint(0, 7) for _ in range(n)]
        if sum(ls) % 2 == 0 and 2 * max(ls) <= sum(ls):
            general(ls); k += 1
    print("muestra al azar sin ordenar n=4,5,6: 30 familias ok")
    # ejemplo (1,1,1,3)
    print("(1,1,1,3): fusion 1+1 ->", (2, 1, 3), "poligono", 2 * 3 <= 6,
          "; fusion 1+3 ->", (4, 1, 1), "poligono", 2 * 4 <= 6)
    general([1, 1, 1, 3])
    print("(1,1,1,3) JM ok")


if __name__ == "__main__":
    main()
