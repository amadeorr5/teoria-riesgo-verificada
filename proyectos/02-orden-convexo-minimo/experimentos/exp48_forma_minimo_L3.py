"""Experimento 48 (intento 27): pmf decrecientes con L_i <= 3 donde S in {c,c+1} NO es alcanzable.
¿La mínima coincide con alguna ley explícita del Lema (leyes_G: cola superior excluyente + cuerpo en 2 enteros;
leyes_G2: colas a ambos lados)? Se reporta el soporte relativo a c y el valor de c."""
import random, sys, collections
from fractions import Fraction as Fr
from lp_comun import gap
from cota_G import leyes_G, leyes_G2, stoploss
import exp22_mezcla_discreta as E
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 48)
def dec(L):
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); return [Fr(x, sum(w)) for x in w]
cnt = collections.Counter(); ejs = []
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 200):
    n = rng.randint(2, 4); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
    mf = [[float(v) for v in m] for m in ms]
    mu = sum(j * v for m in mf for j, v in enumerate(m)); c = int(mu)
    if E.alcanzable(mf, c): continue
    T = sum(1 - m[0] for m in mf)
    if T <= 1: continue
    tg, mk, _, _ = gap(mf)
    mm = dict(mk); mm[-1] = mu + 1
    sop = tuple(k - c for k in sorted(mk) if mm[k - 1] - 2 * mm[k] + mm.get(k + 1, 0) > 1e-7)
    g1 = any(all(abs(float(stoploss(l, k)) - mk[k]) < 1e-7 for k in mk) for _, l in leyes_G(ms))
    g2 = any(all(abs(float(stoploss(l, k)) - mk[k]) < 1e-7 for k in mk) for _, l in leyes_G2(ms))
    cnt[(tg < 1e-8, c, sop, g1, g2)] += 1
    if not (g1 or g2) and len(ejs) < 3: ejs.append(([[str(v) for v in m] for m in ms], c, sop))
for k, v in sorted(cnt.items(), key=str): print(k, v)
for e in ejs: print(e)
