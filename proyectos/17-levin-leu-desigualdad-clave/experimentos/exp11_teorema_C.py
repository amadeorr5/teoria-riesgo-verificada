"""exp11: (1) chequeo de las dos desigualdades por W de la prueba del Lema de inclusión (PRUEBA §7):
 para W ∌ v:  Σ_{z∈W} 1/(y(B)+y_{j(W∖z)}) <= Σ_{j∈N} 1/(y(B)+y_j),  con j(W′) = elemento de N∖W′ de mayor y;
 y el paso y(B) + y_{j(W′)} <= y(C∖W′).
(2) F > 0 en el caso del Teorema C: m = b + 1, a = (r, …, r, a_{b+1}, 0, …, 0)."""
import itertools, math, random
from exp01_reduccion import F_reducida

rng = random.Random(5); mal1 = mal2 = n1 = 0
for t in range(2000):
    c = rng.randint(3, 8); b = rng.randint(1, c - 1); n = c - b
    u = sorted([math.exp(rng.expovariate(1 / rng.choice([0.2, 1, 3]))) for _ in range(c)], reverse=True)
    y = [1 / x for x in u]; B = range(b); N = list(range(b, c)); yB = sum(y[:b])
    for v in B:
        resto = [i for i in range(c) if i != v]
        jW = lambda Wp: max((j for j in N if j not in Wp), key=lambda j: y[j])
        for Wp in itertools.combinations(resto, n - 1):
            n1 += 1
            if yB + y[jW(Wp)] > sum(y[i] for i in range(c) if i not in Wp) * (1 + 1e-12): mal1 += 1
        for W in itertools.combinations(resto, n):
            lhs = sum(1 / (yB + y[jW(tuple(x for x in W if x != z))]) for z in W)
            if lhs > sum(1 / (yB + y[j]) for j in N) * (1 + 1e-12): mal2 += 1
print(f"(1) paso y(B)+y_j <= y(C∖W′): {mal1} fallas en {n1}; desigualdad por W: {mal2} fallas")
neg = tot = 0; peor = 1e9
for t in range(1500):
    c = rng.randint(3, 7); b = rng.randint(1, c - 2); k = c - b - 1; r = rng.uniform(0.3, 3)
    w = sorted([1 + rng.expovariate(rng.choice([0.2, 1, 3])) for _ in range(c)], reverse=True)
    a = [r] * b + [r * rng.uniform(1e-3, 1)] + [0] * k
    f = F_reducida(w, a, b, c, k, r); tot += 1; neg += f <= 0; peor = min(peor, f)
print(f"(2) Teorema C: F <= 0 en {neg} de {tot}; mín F = {peor:.3e}")
