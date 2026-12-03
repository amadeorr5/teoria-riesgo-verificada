# Proyecto 02, triangulo_uniformes.md: las familias "atascadas" del Lema R (3 uniformes + mezcla, (N), sin
# movida que conserve (N)) se verifican con acoplamiento EXACTO. Uso: tri_04_atascadas.py Kmax bmax
import sys, itertools
from fractions import Fraction as Fr
from tri_comun import U, mezcla, acoplar
from tri_03_reduccion_lib import cumpleN, movidas
Kmax, bmax = int(sys.argv[1]), int(sys.argv[2])
tot = ok = 0
for ks in itertools.combinations_with_replacement(range(0, Kmax + 1), 3):
    for b in range(1, bmax + 1):
        for a in range(b):
            d = b - a
            for t in range(1, d):
                if (sum(ks) + a + t) % 2: continue
                M = (sum(ks) + a + t) // 2
                if not cumpleN(ks, b, M): continue
                if any(cumpleN(k2, b2, M2) for mv, k2, a2, b2, M2 in movidas(ks, a, b, M)): continue
                tot += 1
                pi = acoplar([U(k) for k in ks] + [mezcla(Fr(d - t, d), a, b)], {M})
                ok += pi is not None
                if pi is None: print('FALLA', ks, a, b, t, M)
print(f'Kmax={Kmax}, bmax={bmax}: atascadas = {tot}; con acoplamiento exacto = {ok}')
