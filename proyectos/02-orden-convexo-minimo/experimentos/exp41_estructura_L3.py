"""Experimento 41 (intento 19): estructura de la suma mínima para pmf decrecientes con L_i <= 3 cuando
S in {c, c+1} NO es alcanzable. Se mira el soporte de la ley mínima S* (de m_k por segundas diferencias)."""
import random, sys, collections
import numpy as np
from lp_comun import gap
import exp22_mezcla_discreta as E
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 41)
def dec(L):
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); return [x / sum(w) for x in w]
cnt = collections.Counter(); ej = []
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 150):
    n = rng.randint(2, 4); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
    mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
    if E.alcanzable(ms, c): cnt["dos puntos"] += 1; continue
    tg, mk, w, x = gap(ms)
    ks = sorted(mk); m = [mk[k] for k in ks]
    # ley: P(S = k) = m_{k-1} - 2 m_k + m_{k+1}, con m_{-1} = mu + 1
    mm = {k: mk[k] for k in ks}; mm[-1] = mu + 1
    ley = {k: mm[k - 1] - 2 * mm[k] + mm.get(k + 1, 0) for k in ks}
    sop = tuple(sorted(k - c for k, v in ley.items() if v > 1e-7))
    T = sum(1 - mm_[0] for mm_ in ms)
    cnt[("gap>0" if tg > 1e-8 else "existe", "T<=1" if T <= 1 else "T>1", sop)] += 1
    if tg <= 1e-8 and T > 1 and len(ej) < 4: ej.append(([[round(v, 3) for v in q] for q in ms], round(mu, 3), sop))
for k, v in sorted(cnt.items(), key=str): print(k, v)
for e in ej: print(e)
