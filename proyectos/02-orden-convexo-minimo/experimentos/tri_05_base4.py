# Proyecto 02, triangulo_uniformes.md, base (A2-4*): tres uniformes k1<=k2<=k3 < b y W = lam U_a + (1-lam) U_b,
# media M entera, con (N) y k1 + k2 + b > 2M (es donde falla la fusión canónica del Lema R).
# Verificación con acoplamiento EXACTO. Uso: tri_05_base4.py Kmax bmax
import sys, itertools
from fractions import Fraction as Fr
from tri_comun import U, mezcla, acoplar
from tri_03_reduccion_lib import cumpleN
Kmax, bmax = int(sys.argv[1]), int(sys.argv[2])
tot = ok = 0
for ks in itertools.combinations_with_replacement(range(0, Kmax + 1), 3):
    for b in range(ks[2] + 1, bmax + 1):
        for a in range(b):
            d = b - a
            for t in range(1, d):
                if (sum(ks) + a + t) % 2: continue
                M = (sum(ks) + a + t) // 2
                if not cumpleN(ks, b, M) or ks[0] + ks[1] + b <= 2 * M: continue
                tot += 1
                pi = acoplar([U(k) for k in ks] + [mezcla(Fr(d - t, d), a, b)], {M})
                ok += pi is not None
                if pi is None: print('FALLA', ks, a, b, t, M)
print(f'Kmax={Kmax}, bmax={bmax}: familias (A2-4*) = {tot}; con acoplamiento exacto = {ok}')
