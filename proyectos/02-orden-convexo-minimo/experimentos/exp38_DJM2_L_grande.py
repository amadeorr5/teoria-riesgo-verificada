"""Experimento 38 (intento 16): DJM2 (prefijo/sufijo caracteriza S in {c,c+1} para pmf decrecientes) con L hasta 6.
Tras refutar H (intento 13) hay que ver si DJM2 sobrevive con soportes más largos. Incluye leyes 'casi planas'
y con escalones, que son las que rompían H."""
import random, sys
import exp22_mezcla_discreta as E
from exp28_intervalos import chequeo
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 38)
def pref_suf(L): return [(0, 0)] + [(0, k) for k in range(1, L + 1)] + [(s, L - s) for s in range(1, L)]
def dec(L):
    t = rng.random()
    if t < 0.4: w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True)
    elif t < 0.7:  # escalones
        w = []; v = rng.randint(5, 30)
        for j in range(L + 1):
            w.append(v)
            if rng.random() < 0.4: v = max(1, v - rng.randint(1, 10))
    else:  # mezcla de pocas uniformes
        w = [0] * (L + 1)
        for _ in range(2):
            mm = rng.randint(0, L); a = rng.randint(1, 10)
            for j in range(mm + 1): w[j] += a
        w[L] += 1; w = sorted(w, reverse=True)
    return [x / sum(w) for x in w]
if __name__ == "__main__":
    tab = {}; malos = []
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    for it in range(N):
        n = rng.choice([2, 3]); Lmax = 6 if n == 2 else 5
        ms = [dec(rng.randint(2, Lmax)) for _ in range(n)]
        mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
        k = (E.alcanzable(ms, c), chequeo(ms, c, pref_suf)); tab[k] = tab.get(k, 0) + 1
        if k[0] != k[1] and len(malos) < 3: malos.append((ms, c))
    print("(alcanzable, DJM2):", tab)
    for m in malos: print(m)
