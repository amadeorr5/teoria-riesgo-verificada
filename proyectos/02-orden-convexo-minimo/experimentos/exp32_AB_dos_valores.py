"""Experimento 32 (intento 11): pmf decrecientes en {0,1,2}, T = sum P(X_i>=1) > 1.
¿Se puede exigir a la vez N_A = #{X_i>=1} en {b,b+1} (b = floor T), N_B = #{X_i=2} en {g,g+1} (g = floor Q)
y S in {c,c+1}? Si sí, el problema se reduce a tres 'componentes' con conteos fijos (transporte)."""
import itertools, random, sys, math
import numpy as np
from scipy import optimize
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
def dec():
    w = sorted((rng.randint(1, 40) for _ in range(3)), reverse=True); s = sum(w); return [x / s for x in w]
def factible(ms, filtro):
    pts = [x for x in itertools.product(range(3), repeat=len(ms)) if filtro(x)]
    if not pts: return False
    A = [[1.0 if x[i] == v else 0 for x in pts] for i in range(len(ms)) for v in range(3)]
    b = [v for m in ms for v in m]
    r = optimize.linprog(np.zeros(len(pts)), A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return r.status == 0
tab = {}
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 300):
    n = rng.randint(2, 6); ms = [dec() for _ in range(n)]
    T = sum(1 - m[0] for m in ms); Q = sum(m[2] for m in ms); mu = T + Q
    if T <= 1: continue
    c, b, g = math.floor(mu), math.floor(T), math.floor(Q)
    f0 = factible(ms, lambda x: sum(x) in (c, c + 1))
    f1 = factible(ms, lambda x: sum(x) in (c, c + 1) and sum(v >= 1 for v in x) in (b, b + 1) and sum(v == 2 for v in x) in (g, g + 1))
    tab[(f0, f1)] = tab.get((f0, f1), 0) + 1
print("(S en {c,c+1}, ademas N_A y N_B de dos valores):", tab)
