# Proyecto 02, triangulo_uniformes.md, (T): para 0 <= A <= B <= C <= N, decide si (U_A, U_B, U_C) admite
#  - par (A+B+C par): suma constante (A+B+C)/2;
#  - impar: suma en {(A+B+C-1)/2, (A+B+C+1)/2}.
# Afirmativo: certificado EXACTO (Fraction). Negativo: LP infactible (HiGHS, flotante) [N].
# Compara con la condición predicha: par -> C <= A+B; impar -> C <= A+B+1.
import sys
from tri_comun import U, acoplar, factible_lp
N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
mal = 0; cuenta = {'par_si': 0, 'par_no': 0, 'impar_si': 0, 'impar_no': 0}
for C in range(N + 1):
    for B in range(C + 1):
        for A in range(B + 1):
            s = A + B + C
            obj = {s // 2} if s % 2 == 0 else {s // 2, s // 2 + 1}
            pred = (C <= A + B) if s % 2 == 0 else (C <= A + B + 1)
            margs = [U(A), U(B), U(C)]
            if pred:
                ok = acoplar(margs, obj) is not None
            else:
                ok = factible_lp(margs, obj)
            clave = ('par_' if s % 2 == 0 else 'impar_') + ('si' if pred else 'no')
            cuenta[clave] += 1
            if ok != pred:
                mal += 1; print('DISCREPANCIA', A, B, C, 'predicho', pred, 'obtenido', ok)
print(f'N = {N}: ternas {sum(cuenta.values())}, {cuenta}; discrepancias = {mal}')
print('Afirmativos con certificado exacto; negativos por LP infactible.')
