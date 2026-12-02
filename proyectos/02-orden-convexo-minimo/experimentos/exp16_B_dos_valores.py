"""Experimento 16: patrones restringidos a B = #{X_i>=1} en {floor T, ceil T} y S en {c, c+1}.
Si es factible siempre (decrecientes, T>1), la prueba se parte en: (1) conjunto aleatorio R de tamaño b o b+1 con
P(i in R) = alpha_i; (2) W subconjunto de R con tamaño prescripto y P(i in W) = q_i."""
import itertools, random, sys
import numpy as np
from scipy import optimize

def factible(ms):
    n = len(ms)
    al = [m[1] + m[2] for m in ms]; q = [m[2] for m in ms]
    T = sum(al); mu = T + sum(q); c = int(np.floor(mu + 1e-12)); b = int(np.floor(T + 1e-12))
    pats = []
    for x in itertools.product(range(3), repeat=n):
        B = sum(v >= 1 for v in x)
        if B in (b, b + 1) and sum(x) in (c, c + 1):
            pats.append(x)
    if not pats: return False
    A, rhs = [], []
    for i in range(n):
        for v in range(3):
            A.append([1.0 if x[i] == v else 0.0 for x in pats]); rhs.append(ms[i][v])
    r = optimize.linprog(np.zeros(len(pats)), A_eq=np.array(A), b_eq=rhs, bounds=(0, None), method="highs")
    return r.status == 0

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    for n in (2, 3, 4, 5, 6, 7):
        prob = sin = 0
        while prob < 300:
            ms = []
            for _ in range(n):
                w = sorted([rng.randint(0, 20) for _ in range(3)], reverse=True)
                if sum(w) == 0: w[0] = 1
                ms.append(tuple(x / sum(w) for x in w))
            if sum(m[1] + m[2] for m in ms) <= 1: continue
            prob += 1
            if not factible(ms):
                sin += 1
                if sin <= 2: print("SIN", [tuple(round(x, 3) for x in m) for m in ms], flush=True)
        print(f"n={n}: {sin}/300 infactibles con B en dos valores", flush=True)
