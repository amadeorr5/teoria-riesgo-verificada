# Proyecto 02, triangulo_uniformes.md, (A2-3): tres componentes U_A, U_B, W = lam U_a + (1-lam) U_b (0<=a<b),
# con media total M entera. Con t := 2M - A - B - a se tiene lam = (d - t)/d, d = b - a, 0 < t < d.
# Condición conjeturada (son las necesarias de soporte): max(A,B,b) <= M <= min(A+B, A+b, B+b).
# Afirmativo: certificado EXACTO. Negativo: LP infactible [N]. Uso: tri_02_mezcla3.py NAB Nb
import sys
from fractions import Fraction as Fr
from tri_comun import U, mezcla, acoplar, factible_lp
NAB = int(sys.argv[1]); Nb = int(sys.argv[2])
cont = {'si': 0, 'no': 0}; mal = []
for B in range(NAB + 1):
    for A in range(B + 1):
        for b in range(1, Nb + 1):
            for a in range(b):
                d = b - a
                for t in range(1, d):
                    if (A + B + a + t) % 2: continue
                    M = (A + B + a + t) // 2
                    lam = Fr(d - t, d)
                    cond = max(A, B, b) <= M <= min(A + B, A + b, B + b)
                    margs = [U(A), U(B), mezcla(lam, a, b)]
                    ok = (acoplar(margs, {M}) is not None) if cond else factible_lp(margs, {M})
                    cont['si' if cond else 'no'] += 1
                    if ok != cond: mal.append((A, B, a, b, t, M, cond, ok))
for x in mal[:30]: print('DISCREPANCIA (A,B,a,b,t,M,cond,obtenido) =', x)
print(f'NAB={NAB}, Nb={Nb}: casos {cont}; discrepancias = {len(mal)}')
