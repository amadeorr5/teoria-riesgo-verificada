"""exp07 — Dentro de la clase diádica: ¿S_theta <=_st S_phi <=> theta mayoriza a phi?

exp06 encontró que la Conjetura 5 (refinamiento) es falsa en el rango probado:
theta = (1/2, 1/8, 1/8, 1/8, 1/8) y phi = (1/4, 1/4, 1/4, 1/8, 1/8) cumplen dominancia exacta en todos los
umbrales <= 2048, aunque phi no refina a theta. Pero theta ≻ phi (mayorización).
Acá: todos los vectores de Kraft con k <= KMAX y largo <= LMAX; para cada par ordenado se compara
dom (exacto, umbrales <= YMAX, aritmética entera en diad.py) con mayorización y con refinamiento.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from diad import domina
from exp06_refinamiento_kraft import refina
import sys

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 4
LMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 6
YMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 256

def kraft(K, L):
    pesos = [F(1, 2 ** k) for k in range(K + 1)]
    return [c for n in range(1, L + 1) for c in combinations_with_replacement(pesos, n) if sum(c) == 1]

def mayoriza(th, ph):
    n = max(len(th), len(ph))
    a = sorted(th, reverse=True) + [F(0)] * (n - len(th))
    b = sorted(ph, reverse=True) + [F(0)] * (n - len(ph))
    sa = sb = F(0)
    for x, y in zip(a, b):
        sa += x; sb += y
        if sa < sb: return False
    return True

if __name__ == "__main__":
    V = kraft(KMAX, LMAX)
    print(f"{len(V)} vectores de Kraft (k<={KMAX}, largo<={LMAX}), YMAX={YMAX}")
    cuenta = {}
    for t in V:
        for p in V:
            if t == p: continue
            d = domina(t, p, YMAX)[0]
            m = mayoriza(t, p); r = refina(t, p)
            cuenta[(d, m, r)] = cuenta.get((d, m, r), 0) + 1
            if d != m:
                print("DOM != MAYORIZACION:", [str(x) for x in t], [str(x) for x in p], "dom", d, "may", m, "ref", r)
    for k, v in sorted(cuenta.items()):
        print("(dom, mayoriza, refina) =", k, ":", v)

# Lista de pares con dominancia sin refinamiento (contraejemplos numéricos a la Conjetura 5)
if __name__ == "__main__":
    print("--- dominancia sin refinamiento ---")
    for t in V:
        for p in V:
            if t != p and not refina(t, p) and domina(t, p, YMAX)[0]:
                print([str(x) for x in t], "<=_st", [str(x) for x in p])
