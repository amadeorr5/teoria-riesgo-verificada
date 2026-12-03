"""exp01 — Caso de signos ±1 (marginales X_i ∈ {−1,+1}, q_i = P(X_i = −1)).
max E[∏X_i] = 1 − 2·min P(#{X_i = −1} impar). Conjetura [C→D]:
  min P(impar) = δ(q) := max(0, max_{|S| impar} [1 − Σ_{i∈S}(1 − q_i) − Σ_{i∉S} q_i]).
  min E[∏X_i] = −1 + 2·min P(par), con min P(par) = max(0, max_{|S| par} [...]).
Verifica con LP exacto (fracciones) en d = 3..6 con q al azar racional."""
import itertools, random
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
def lp_min(q, paridad):  # paridad 1: minimizar P(|T| impar); 0: P(|T| par)
    d = len(q); pats = list(itertools.product([0, 1], repeat=d))  # 1 = signo −1
    c = [1.0 if sum(t) % 2 == paridad else 0.0 for t in pats]
    A = [[float(t[i]) for t in pats] for i in range(d)] + [[1.0] * len(pats)]
    b = [float(x) for x in q] + [1.0]
    r = linprog(c, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return r.fun
def formula(q, paridad):
    d = len(q); best = F(0)
    for k in range(d + 1):
        if k % 2 != paridad: continue
        for S in itertools.combinations(range(d), k):
            v = 1 - sum(1 - q[i] for i in S) - sum(q[i] for i in range(d) if i not in S)
            best = max(best, v)
    return best
random.seed(0); mal = 0; tot = 0
for d in range(2, 7):
    for _ in range(300):
        q = [F(random.randint(0, 20), 20) for _ in range(d)]
        for par in (1, 0):
            tot += 1
            if abs(lp_min(q, par) - float(formula(q, par))) > 1e-9: mal += 1; print("DIFIERE", d, q, par, lp_min(q, par), formula(q, par))
print("casos:", tot, "diferencias:", mal)
