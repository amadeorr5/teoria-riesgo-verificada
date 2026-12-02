"""exp06 — Conjetura 5 dentro de una sola clase de fase (pesos diádicos).

Se enumeran todos los vectores de Kraft (multiconjuntos de 2^{-k}, k <= 3, que suman 1, largo <= 5) y,
para cada par ordenado (theta, phi), se compara:
  dom = [S_theta <=_st S_phi]  verificado en todos los átomos y <= YMAX (exacto);
  ref = phi refina a theta (partición de phi en bloques de suma theta_i con piezas <= theta_i).
La conjetura dice dom == ref. Se reportan los desacuerdos.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from exp04_comparar_pesos import atomos, P_ge
import sys

YMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2 ** 7


def kraft_vectors(K=3, L=5):
    pesos = [F(1, 2 ** k) for k in range(0, K + 1)]
    out = []
    for n in range(1, L + 1):
        for c in combinations_with_replacement(pesos, n):
            if sum(c) == 1:
                out.append(tuple(sorted(c, reverse=True)))
    return out


def refina(theta, phi):
    phi = sorted(phi, reverse=True)
    theta = sorted(theta, reverse=True)

    def bt(i, restos, usados):
        if i == len(phi):
            return all(r == 0 for r in restos)
        for j in range(len(restos)):
            if phi[i] <= restos[j] and phi[i] <= theta[j] and (j == 0 or restos[j] != restos[j - 1] or theta[j] != theta[j - 1] or True):
                restos[j] -= phi[i]
                if bt(i + 1, restos, usados):
                    restos[j] += phi[i]
                    return True
                restos[j] += phi[i]
        return False

    return bt(0, list(theta), None)


def domina(theta, phi):
    ys = sorted(set(atomos(theta, YMAX)))
    for y in ys:
        if P_ge(theta, y) > P_ge(phi, y):
            return False, y
    return True, None


if __name__ == "__main__":
    V = kraft_vectors()
    print("vectores de Kraft:", len(V))
    desac = 0; tot = 0
    for th in V:
        for ph in V:
            if th == ph:
                continue
            tot += 1
            d, y = domina(th, ph)
            r = refina(th, ph)
            if d != r:
                desac += 1
                print("DESACUERDO", [str(x) for x in th], [str(x) for x in ph], "dom", d, "ref", r, "testigo", y)
    print(f"pares {tot}, desacuerdos {desac}, YMAX={YMAX}")
