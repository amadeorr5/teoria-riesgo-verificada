"""Experimento 23: forma explícita de la conjetura DJM (mezclabilidad discreta de pmf decrecientes).
Con L_i = máx. del soporte, B = sum L_i:
  S ∈ {c, c+1} alcanzable  <=>  (i) max L_i <= c+1, (ii) sum_i E min(X_i, c) >= c,
                                (iii) max L_i <= B-c, (iv) sum_i E min(L_i - X_i, B-c-1) >= B-c-1.
Se prueba con pmf decrecientes al azar y con uniformes discretas U{0..m} (los "ladrillos": toda pmf
decreciente es mezcla de uniformes, con pesos (m+1)(f(m)-f(m+1)))."""
import sys, random
import exp22_mezcla_discreta as E
def cond(ms, c):
    L = [len(m) - 1 for m in ms]; B = sum(L)
    i_ = max(L) <= c + 1; iii = max(L) <= B - c
    ii = sum(sum(v * min(j, c) for j, v in enumerate(m)) for m in ms) >= c - 1e-12
    iv = sum(sum(v * min(len(m) - 1 - j, B - c - 1) for j, v in enumerate(m)) for m in ms) >= B - c - 1 - 1e-12
    return i_ and ii and iii and iv
if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
    for nombre, gen in [("decrecientes", lambda: (lambda w: [x / sum(w) for x in w])(sorted((rng.randint(1, 30) for _ in range(rng.randint(1, 4) + 1)), reverse=True))),
                        ("uniformes", lambda: (lambda m: [1 / (m + 1)] * (m + 1))(rng.randint(0, 5)))]:
        tab = {}; malos = []
        for it in range(300):
            n = rng.choice([2, 3, 4]); ms = [gen() for _ in range(n)]
            mu = sum(j * v for m in ms for j, v in enumerate(m))
            for c in {int(mu), int(mu) - 1, int(mu) + 1}:
                if c < 0: continue
                k = (E.alcanzable(ms, c), cond(ms, c)); tab[k] = tab.get(k, 0) + 1
                if k[0] != k[1] and len(malos) < 4: malos.append(([len(m) - 1 for m in ms], c, round(mu, 3), k))
        print(nombre, tab, malos)
