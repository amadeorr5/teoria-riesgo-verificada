"""eta_L numerico: primer p > 1/2 en que el torneo entre patrones de longitud
<= L deja de ser el de p = 1/2+ (orden lexicografico de PRUEBA.md).
Referencia: signos en p = 1/2 + 1e-7. Barrido geometrico de eps = p - 1/2
(razon 1.03) y biseccion del primer cambio. Tambien informa si en ese primer
cambio aparece un ciclo, y el primer eps del barrido con ciclo (si hay)."""
import sys
import numpy as np
from carrera import Familia, todos, ciclos

L = int(sys.argv[1]); T0 = int(sys.argv[2]); epsmax = float(sys.argv[3])
pats = todos(L)
F = Familia(pats)
def signos(eps):
    M = F.win(0.5 + eps, T0)
    D = M - 0.5
    return np.where(D > 1e-13, 1, np.where(D < -1e-13, -1, 0)), M
R, _ = signos(1e-7)
mask = R != 0
def cambia(eps):
    S, M = signos(eps)
    return bool((S[mask] != R[mask]).any()), M
eps = 1e-6; prev = 1e-7; primer = None; primer_ciclo = None
while eps < epsmax:
    c, M = cambia(eps)
    if c and primer is None:
        lo, hi = prev, eps
        for _ in range(40):
            mid = (lo * hi) ** 0.5
            if cambia(mid)[0]:
                hi = mid
            else:
                lo = mid
        primer = hi
        S, _ = signos(hi * 1.0000001)
        i, j = np.argwhere((S != R) & mask)[0]
        par = ("".join(map(str, pats[i])), "".join(map(str, pats[j])))
    if primer is not None:
        n, ej = ciclos(M, maxlist=1)
        if n:
            primer_ciclo = (eps, ej)
            break
    prev = eps; eps *= 1.03
print(f"L={L}: eta_L ~ {primer:.4e} (2^L eta = {primer * 2**L:.3f}); primer par que cruza {par}")
print(f"   primer ciclo en el barrido: {primer_ciclo}")
