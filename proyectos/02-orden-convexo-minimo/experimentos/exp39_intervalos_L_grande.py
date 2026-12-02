"""Experimento 39 (intento 17): tras refutar DJM2 (exp38), ¿la familia de INTERVALOS de niveles (exp28)
caracteriza la factibilidad de S in {c,c+1} para pmf decrecientes con L hasta 5-6? (n = 2 está probado por banda.)"""
import random, sys
import exp22_mezcla_discreta as E
from exp28_intervalos import chequeo, intervalos
import exp38_DJM2_L_grande as D
D.rng.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 39)
tab = {}; malos = []
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 200):
    n = 3; ms = [D.dec(D.rng.randint(2, 5)) for _ in range(n)]
    mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
    k = (E.alcanzable(ms, c), chequeo(ms, c, intervalos)); tab[k] = tab.get(k, 0) + 1
    if k[0] != k[1] and len(malos) < 3: malos.append(([[round(v, 4) for v in m] for m in ms], c))
print("n=3 (alcanzable, intervalos):", tab, malos)
