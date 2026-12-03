"""Lema C, holgura real: para pares de una clase con indice superior distinto m
(d_m(X) > d_m(Y)), cociente entre los terminos negativos con pesos 2^{b-m}
(b < m) y A = d_m(X) - d_m(Y). La prueba acota ese cociente por 0,41 (1 + delta)."""
import itertools, sys
from fractions import Fraction as Fr
from collections import defaultdict
peor_glob = Fr(10)
for L in range(2, int(sys.argv[1]) + 1):
    cl = defaultdict(set)
    for s in itertools.product((0,1), repeat=L):
        B = tuple(b for b in range(1, L+1) if s[:b] == s[L-b:])
        cl[B].add(tuple(2*sum(s[:b]) - b for b in B))
    peor = Fr(0); ej = None
    for B, ds in cl.items():
        for x in ds:
            for y in ds:
                dd = [a - b for a, b in zip(x, y)]
                top = max((i for i in range(len(B)) if dd[i]), default=None)
                if top is None or dd[top] < 0: continue
                m = B[top]
                neg = sum(Fr(2) ** (B[i] - m) * max(0, -dd[i]) for i in range(top))
                r = neg / dd[top]
                if r > peor: peor, ej = r, (B, x, y)
    peor_glob = min(peor_glob, peor)
    print(L, "max negativos/A (pesos 2^{b-m}) =", float(peor), ej, flush=True)
