"""Cómputo exacto y rápido para pesos diádicos: D*S es entero si D = 2^K es denominador común.

pmf(theta, ymax) devuelve (D, lista c) con c[v] = 2^E * P(D*S = v) para v < D*ymax (enteros exactos),
E fijo. Así las comparaciones de colas son comparaciones de enteros.
"""
from fractions import Fraction as F


def pmf(theta, ymax):
    D = max(t.denominator for t in theta)
    V = D * ymax
    # cada sumando: (D*theta_i) * 2^j con prob 2^{-j}; truncamos en valor < V
    J = V.bit_length() + 1
    E = 0
    c = [0] * V
    c[0] = 1
    for t in theta:
        w = int(t * D)
        nueva = [0] * V
        for v, cv in enumerate(c):
            if cv == 0:
                continue
            j = 1
            while v + w * 2 ** j < V:
                nueva[v + w * 2 ** j] += cv << (J - j)
                j += 1
        E += J
        c = nueva
    return D, c, E


def colas_ge(theta, ymax, D_comun):
    """vector A[u] = 2^E * P(D_comun*S >= u) para u = 0..D_comun*ymax (E común devuelto)."""
    D, c, E = pmf(theta, ymax)
    assert D_comun % D == 0
    f = D_comun // D
    V = D_comun * ymax
    tot = 1 << E
    acum = 0
    A = [0] * (V + 1)
    # P(D_comun S < u) = sum_{v : f*v < u} c[v]
    menores = [0] * (V + 1)
    for v, cv in enumerate(c):
        if f * v + 1 <= V:
            menores[f * v + 1] += cv
    run = 0
    for u in range(V + 1):
        run += menores[u]
        A[u] = tot - run
    return A, E


def domina(theta, phi, ymax):
    """S_theta <=_st S_phi en todos los umbrales y <= ymax (y en la red común). Devuelve (bool, y testigo)."""
    Dc = max(max(t.denominator for t in theta), max(t.denominator for t in phi))
    A, Ea = colas_ge(theta, ymax, Dc)
    B, Eb = colas_ge(phi, ymax, Dc)
    for u in range(len(A)):
        # comparar A[u]/2^Ea con B[u]/2^Eb
        if (A[u] << Eb) > (B[u] << Ea):
            return False, F(u, Dc)
    return True, None
