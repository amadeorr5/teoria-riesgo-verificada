"""Experimento 10: marginales en {0,1,2}. ¿Cuándo se puede acoplar con S en {floor(mu), ceil(mu)}?
Clases: 'dec' (r>=p>=q), 'pq' (sólo p>=q), 'libre'. Sólo casos con sum P(X>=1) > 1.
"""
import random, sys
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize
from lp_comun import armar

def factible_dos_puntos(margs):
    mu = sum(f[1] + 2 * f[2] for f in margs)
    c = mu.numerator // mu.denominator
    vals = {c, c + 1} if mu != c else {c}
    puntos, S, A, b = armar(margs)
    ok = np.array([s in vals for s in S])
    if not ok.any():
        return False
    r = optimize.linprog(np.zeros(ok.sum()), A_eq=A[:, ok], b_eq=b, bounds=(0, None), method="highs")
    return r.status == 0

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    for clase in ("dec", "pq", "libre"):
        for n in (2, 3, 4, 5):
            prob = fallas = 0
            ej = None
            while prob < 300:
                margs = []
                for _ in range(n):
                    w = sorted([rng.randint(0, 20) for _ in range(3)], reverse=True)
                    if clase == "pq":
                        w = [rng.randint(0, 20)] + sorted([rng.randint(0, 20) for _ in range(2)], reverse=True)
                    if clase == "libre":
                        w = [rng.randint(0, 20) for _ in range(3)]
                    if sum(w) == 0:
                        w[0] = 1
                    margs.append([Fr(x, sum(w)) for x in w])
                if sum(f[1] + f[2] for f in margs) <= 1:
                    continue
                prob += 1
                if not factible_dos_puntos(margs):
                    fallas += 1
                    ej = ej or [[str(p) for p in f] for f in margs]
            print(f"{clase} n={n}: {fallas}/300 sin acople en dos puntos", ej if ej else "", flush=True)
