"""Experimento 45 (intento 24): L = 3 decrecientes, factibles. Peso de las dos capas de arriba V = 2 N2 + N3
(N_t = #{X_i >= t}); la capa de abajo debe dar |A1 minus A2| = S - V. ¿Se puede exigir además:
  W2: V en una ventana de ancho 2 ({v, v+1, v+2}) con N3 y N2 de dos valores?
  W1: V en {v, v+1}?
  RN23: N2 y N3 de dos valores (sin restricción de V)?"""
import itertools, random, sys, math
from exp43_restricciones_L3 import fact, dosv
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 45)
def dec(L):
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); return [x / sum(w) for x in w]
tab = {}
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 150):
    n = rng.randint(2, 5); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
    mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
    base = lambda x: sum(x) in (c, c + 1)
    if not fact(ms, base): continue
    EN = {t: sum(sum(m[t:]) for m in ms if len(m) > t) for t in (1, 2, 3)}
    N = lambda x, t: sum(v >= t for v in x)
    rn = lambda x: dosv(N(x, 2), EN[2]) and dosv(N(x, 3), EN[3])
    V = lambda x: 2 * N(x, 2) + N(x, 3)
    EV = 2 * EN[2] + EN[3]
    w2 = any(fact(ms, lambda x, v=v: base(x) and rn(x) and v <= V(x) <= v + 2) for v in range(math.floor(EV) - 2, math.floor(EV) + 1))
    w1 = fact(ms, lambda x: base(x) and V(x) in (math.floor(EV), math.floor(EV) + 1))
    r = (fact(ms, lambda x: base(x) and rn(x)), w2, w1)
    tab[r] = tab.get(r, 0) + 1
print("(RN23, W2, W1):", tab)
