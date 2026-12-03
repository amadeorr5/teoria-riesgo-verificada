"""R4 (iii), n = 3, F escalonada (3 en [0,1/4), 1/3 en [1/4,1]), λ = (1/4,1/4,1/2), c = 3/4:
LP reticular de masa atómica con puntos (j+1/3)h (la suma de tres es (s+1)h), K = 8..64."""
import numpy as np, sys
sys.path.insert(0, '.')
from exp05_n3_reticulado import cellmass_fn, maxatom
from exp06_n3_medio import stepcdf
F = stepcdf(3, 0.25)
c = 0.75
for K in (8, 16, 32, 48, 64):
    h = 1 / K; s = int(round(c / h)) - 1; M = int(round(1.5 * K)) + 1
    mR = [cellmass_fn(F, 1.0, M, h)] * 3
    mL = [cellmass_fn(F, sc, M, h) for sc in (0.75, 0.75, 1.5)]
    print('K=%d  izq=%.5f  der=%.5f' % (K, maxatom(mL, s), maxatom(mR, s)), flush=True)
