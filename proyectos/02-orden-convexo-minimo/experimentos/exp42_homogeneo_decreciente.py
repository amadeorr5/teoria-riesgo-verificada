"""Experimento 42 (intento 21): n copias de UNA pmf decreciente en {0..L}. ¿La mínima es siempre la forma explícita
'cola superior excluyente + cuerpo en dos enteros' (leyes_G de cota_G, alcanzable)? Candidato a teorema
(versión discreta de Wang-Wang 2011 / BJW 2014)."""
import random, sys, itertools
import numpy as np
from scipy import optimize
from fractions import Fraction as Fr
from lp_comun import gap, armar
from cota_G import leyes_G, stoploss
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 42)
tab = {}
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 120):
    L = rng.randint(2, 5); n = rng.choice([2, 3, 4]) if L <= 3 else rng.choice([2, 3])
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); f = [Fr(x, sum(w)) for x in w]
    ms = [f] * n
    tg, mk, _, _ = gap([[float(v) for v in f]] * n)
    existe = tg < 1e-8
    explicita = any(all(abs(float(stoploss(ley, k)) - mk[k]) < 1e-7 for k in mk) for T, ley in leyes_G(ms)) if existe else None
    k = (existe, explicita); tab[k] = tab.get(k, 0) + 1
print("homogéneas decrecientes (existe, mínima = ley G explícita):", tab)
