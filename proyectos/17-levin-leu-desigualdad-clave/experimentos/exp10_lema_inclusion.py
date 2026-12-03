"""exp10: modelo V con |V| = 1 (m = b + 1, α_1 = … = α_b = 1). Con S ~ CB_b(u) (P(S) ∝ u^S) y W = C∖S:
  ν_R(v) = P_C(v ∉ S),   ν_L(v) = Σ_{j ∉ B} P_{B∪j}(v ∉ S)   (para v ∉ B sólo cuenta j = v).
La dominancia en la recta se sigue de:
  (a) v ∉ B: P_C(v ∉ S) >= P_{B∪v}(v ∉ S)  [dependencia negativa del muestreo condicional de Bernoulli]
  (b) v ∈ B: P_C(v ∉ S) <= Σ_{j∉B} P_{B∪j}(v ∉ S) = y_v Σ_{j∉B} 1/(y(B) + y_j),  y = 1/u   [lema a probar].
Se testea (b) con B = los b mayores u, y (control) con B arbitrario."""
import itertools, math
import numpy as np

def prueba(ordenado, N, seed):
    rng = np.random.default_rng(seed); malos = tot = 0
    for t in range(N):
        c = int(rng.integers(3, 9)); b = int(rng.integers(1, c))
        u = list(np.exp(rng.exponential(rng.choice([0.1, 0.5, 1, 3]), c)))
        if ordenado: u = sorted(u, reverse=True)
        else: rng.shuffle(u)
        Ss = list(itertools.combinations(range(c), b)); w = {S: math.prod(u[i] for i in S) for S in Ss}; Z = sum(w.values())
        y = [1 / x for x in u]; yB = sum(y[:b])
        for v in range(b):
            lhs = sum(w[S] for S in Ss if v not in S) / Z
            rhs = y[v] * sum(1 / (yB + y[j]) for j in range(b, c))
            tot += 1; malos += lhs > rhs * (1 + 1e-12)
    return malos, tot

if __name__ == "__main__":
    print("(b) con B = los b mayores u: fallas", prueba(True, 3000, 0))
    print("(b) con B arbitrario (control): fallas", prueba(False, 3000, 1))
