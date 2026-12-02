"""Experimento 40 (intento 18): ¿el Teorema A sigue valiendo si se agregan Bernoulli ARBITRARIAS (p > 1/2 permitido)
a las pmf decrecientes en {0,1,2}? Es decir: T > 1 => S in {floor mu, ceil mu} alcanzable."""
import random, sys, math
import exp22_mezcla_discreta as E
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 40)
tab = {}; malos = []
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 400):
    k = rng.randint(1, 3); n2 = rng.randint(1, 4); ms = []
    for _ in range(k):
        p = rng.randint(1, 19) / 20; ms.append([1 - p, p])
    for _ in range(n2):
        w = sorted((rng.randint(1, 40) for _ in range(3)), reverse=True); ms.append([x / sum(w) for x in w])
    T = sum(1 - m[0] for m in ms); mu = sum(j * v for m in ms for j, v in enumerate(m))
    if T <= 1 or abs(mu - round(mu)) < 1e-9: continue
    f = E.alcanzable(ms, math.floor(mu)); tab[f] = tab.get(f, 0) + 1
    if not f and len(malos) < 3: malos.append(([[round(v, 3) for v in m] for m in ms], round(mu, 3)))
print("Bernoulli arbitrarias + decrecientes {0,1,2}, T>1: alcanzable:", tab, malos)
