"""Experimento 29 (intento 8b): familia reducida: para cada i, un PREFIJO {1..k} (funcional E min(X_i,k))
o un SUFIJO {k+1..L_i} (funcional E (X_i-k)_+). ¿Alcanza para pmf decrecientes? Más casos y n = 4."""
import random, sys
import exp22_mezcla_discreta as E
from exp28_intervalos import chequeo
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 33)
def pref_suf(L): return [(0, 0)] + [(0, k) for k in range(1, L + 1)] + [(s, L - s) for s in range(1, L)]
def dec(L):
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); return [x / sum(w) for x in w]
tab = {}; malos = []
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 300):
    n = rng.choice([2, 3, 4]); ms = [dec(rng.randint(1, 4 if n < 4 else 3)) for _ in range(n)]
    mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
    k = (E.alcanzable(ms, c), chequeo(ms, c, pref_suf)); tab[k] = tab.get(k, 0) + 1
    if k[0] != k[1] and len(malos) < 3: malos.append(([[round(v, 4) for v in m] for m in ms], c))
print("decrecientes (alcanzable, prefijo/sufijo ok):", tab, malos)
