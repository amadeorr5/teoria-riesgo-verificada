"""exp06: ¿cuál es la convención correcta del prefijo en el Lema 1 (2.5) de Grigutis–Petkelis?

El texto impreso define G_{X_N+X_1+...+X_0} := 1, es decir, el término j = 1 de la suma lleva el
prefijo 1. En los bloques B_j de la matriz (2.7), en cambio, la columna de pi^(1) (término j = N)
lleva el prefijo 1 y la de pi^(j+1) lleva G_{X_N+X_1+...+X_{j-1}}.  Aquí evaluamos, en las raíces
alpha de G_{S_N} = 1 dentro del disco, el lado izquierdo con las probabilidades verdaderas
pi^{(j)}_i = P(M_j = i), con tres convenciones:
  (a) "impresa": prefijo 1 en j = 1, G_{X_N+X_1+..+X_{j-1}} para j >= 2 (j = N lleva G_{S_N});
  (b) "matriz":  prefijo 1 en j = N, G_{X_N+X_1+..+X_{j-1}} para j <= N-1;
  (c) "cíclica": prefijo G_{X_N} en j = 1 (o sea, todo multiplicado por G_{X_N}).
Si (2.5) vale, el lado izquierdo tiene que anularse en las raíces.
"""
import random
import numpy as np
from exp05_grigutis_petkelis import ley, pgf_coef, evalL, verdad, sistema

rng = random.Random(5)
res = {"a": 0.0, "b": 0.0, "c": 0.0}
n = 0
while n < 12:
    N = rng.randint(2, 3)
    leyes = [ley(rng, -rng.randint(1, 3), rng.randint(0, 3)) for _ in range(N)]
    A, b, var, dentro, ES, kap = sistema(leyes)
    if ES >= -0.05 or not dentro:
        continue
    n += 1
    g = verdad(leyes, L=1500, it=40000)

    def pi(j, i):
        return g[j][i] - (g[j][i - 1] if i > 0 else 0.0)

    def lhs(s, conv):
        tot = 0
        for j in range(N):  # j 0-based  <->  j+1 del paper
            mj, pj = leyes[j]
            F = np.cumsum(pj)
            pre = [leyes[N - 1]] + leyes[:j]  # X_N + X_1 + ... + X_{j}  (0-based)
            if conv == "a":
                G = 1.0 if j == 0 else evalL(*pgf_coef(pre), s)
            elif conv == "b":
                G = 1.0 if j == N - 1 else evalL(*pgf_coef(pre), s)
            else:
                G = evalL(*pgf_coef(pre), s)
            inner = sum(pi((j + 1) % N, i) * sum(s ** (r + i) * F[r] for r in range(-mj - i))
                        for i in range(-mj))
            tot += s ** mj * G * inner
        return tot
    for c in res:
        res[c] = max(res[c], max(abs(lhs(a, c)) for a in dentro))
print("max |LHS(2.5)/(1-s)| en las raíces, 12 casos:", {k: f"{v:.2e}" for k, v in res.items()})
