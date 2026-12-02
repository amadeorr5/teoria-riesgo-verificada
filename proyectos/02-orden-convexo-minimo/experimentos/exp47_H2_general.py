"""Experimento 47 (intento 26): pmf ARBITRARIAS en {0,1,2} (no decrecientes). Casos con S in {c,c+1} alcanzable.
¿Sigue funcionando la construcción del Teorema A (β = {X=2} en arcos consecutivos + flujo para los 1)?
Con un orden al azar, y con algún orden (n <= 5)."""
import itertools, random, sys, math
from exp33_B_arcos_P_flujo import prueba
import exp22_mezcla_discreta as E
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 47)
tab = {}
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 300):
    n = rng.randint(2, 5); ms = []
    for _ in range(n):
        w = [rng.randint(0, 20) for _ in range(3)]; w[0] += 1; ms.append([x / sum(w) for x in w])
    mu = sum(j * v for m in ms for j, v in enumerate(m)); c = math.floor(mu)
    if not E.alcanzable(ms, c): continue
    o = list(range(n)); rng.shuffle(o)
    r = (prueba(ms, o), any(prueba(ms, list(p)) for p in itertools.permutations(range(n))))
    tab[r] = tab.get(r, 0) + 1
print("arbitrarias {0,1,2}, factibles: (orden al azar, algún orden):", tab)
