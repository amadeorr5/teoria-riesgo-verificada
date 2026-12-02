"""Experimento 49 (intento 28): pmf decrecientes con L_i <= 3.
(a) ¿mu >= 3 (c >= 3) implica S in {c, c+1} alcanzable?  (b) con c = 2: ¿dos puntos o G_3?  n = 2..7."""
import random, sys, math, collections
import exp22_mezcla_discreta as E
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 49)
def dec(L):
    t = rng.random()
    if t < .6: w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True)
    elif t < .8: w = [1] * (L + 1)
    else: a = rng.randint(2, 10); w = [a] + [1] * L
    return [x / sum(w) for x in w]
cnt = collections.Counter(); malos = []
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 300):
    n = rng.randint(2, 7); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
    mu = sum(j * v for m in ms for j, v in enumerate(m)); c = math.floor(mu)
    if mu < 3 or abs(mu - round(mu)) < 1e-9: continue
    if sum(1 - m[0] for m in ms) <= 1: continue
    ok = E.alcanzable(ms, c); cnt[(n, ok)] += 1
    if not ok and len(malos) < 3: malos.append(([[round(v, 3) for v in m] for m in ms], c))
print(sorted(cnt.items())); print(malos)
