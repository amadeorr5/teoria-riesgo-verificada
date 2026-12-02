"""Experimento 64 (intento 42): vía perturbación para K3.
Si para pmf decrecientes f (T > 1, mu < 3) con S >= 2 factible existe una perturbación decreciente f_eps -> f
con S >= 2 INFACTIBLE, entonces pi*_eps tiene un punto con S = 1, el Lema 6 da S <= 3, y en el límite sale K3 para f.
Se prueba f_eps = (1-eps) f_i + eps delta_0 en UNA coordenada i (la que convenga) o en todas."""
import sys
from exp58_afirmacion_Z import dec, rng, factible
def mezcla(m, eps): return [(1 - eps) * v + (eps if j == 0 else 0) for j, v in enumerate(m)]
if __name__ == "__main__":
    tab = {}; malos = []; vistos = 0
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 2000):
        n = rng.randint(2, 5); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
        mu = sum(j * v for m in ms for j, v in enumerate(m)); T = sum(1 - m[0] for m in ms)
        if mu >= 3 or T <= 1 or not factible(ms, lambda s: s >= 2): continue
        vistos += 1
        eps = 1e-4
        todas = not factible([mezcla(m, eps) for m in ms], lambda s: s >= 2)
        una = any(not factible([mezcla(m, eps) if k == i else m for k, m in enumerate(ms)], lambda s: s >= 2) for i in range(n))
        k = (todas, una); tab[k] = tab.get(k, 0) + 1
        if not todas and len(malos) < 4: malos.append(([[round(v, 3) for v in m] for m in ms], round(mu, 3)))
    print("casos con S>=2 factible:", vistos, "(rompe con todas, rompe con una):", tab, malos)
