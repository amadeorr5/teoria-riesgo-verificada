"""exp08: cadena intermedia para b = 2. Con ρ_T = P_T/e_2(T) y K = C(c−2, m−2):
  R = K·Σ_T e_2(T)ρ_T / Σ_T e_2(T)              (todos los T, peso e_2(T))
  M = K·Σ_{T∋1} ω(T)ρ_T / Σ_{T∋1} ω(T),  ω(T) = e_2(T)/E_1(T),  E_1(T) = u_1·(U − u_1) + e_2(T∖1)
      (E_1 suma u^S sobre los pares S que contienen a 1, en todo C, o que están dentro de T)
  L = K·promedio uniforme de ρ_T sobre T ⊇ {1,2}.
Se testea R <= M <= L con u y α al azar (incluye escalas extremas)."""
import itertools, math, sys
import numpy as np
from exp01_reduccion import perm, esym

def cadena(u, al, c, m):
    Ts = list(itertools.combinations(range(c), m)); K = math.comb(c - 2, m - 2); U = sum(u)
    rho = {T: perm(T, u, al) / esym([u[j] for j in T], 2) for T in Ts}
    e2 = {T: esym([u[j] for j in T], 2) for T in Ts}
    R = K * sum(e2[T] * rho[T] for T in Ts) / sum(e2.values())
    T1 = [T for T in Ts if 0 in T]
    om = {T: e2[T] / (u[0] * (U - u[0]) + esym([u[j] for j in T if j != 0], 2)) for T in T1}
    M = K * sum(om[T] * rho[T] for T in T1) / sum(om.values())
    T12 = [T for T in T1 if 1 in T]
    L = K * sum(rho[T] for T in T12) / len(T12)
    return R, M, L

if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 8); N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    f1 = f2 = 0; peor1 = peor2 = np.inf
    for t in range(N):
        c = int(rng.integers(4, 8)); m = int(rng.integers(3, c))
        if c == 7 and m == 6 and rng.random() < 0.7: continue
        u = sorted(np.exp(rng.exponential(rng.choice([0.05, 0.3, 1, 3, 6]), c)), reverse=True)
        al = [1 + rng.exponential(rng.choice([0.05, 1, 5])), 1.0] + sorted(rng.uniform(0, 1, m - 2) ** rng.choice([0.2, 1, 5]), reverse=True)
        al = [max(a, 1e-6) for a in al]
        R, M, L = cadena(u, al, c, m)
        d1, d2 = (M - R) / abs(M), (L - M) / abs(L)
        peor1, peor2 = min(peor1, d1), min(peor2, d2)
        f1 += d1 < -1e-12; f2 += d2 < -1e-12
    print(f"{N} casos b = 2 (c = 4..7): R > M en {f1} (mín. (M−R)/M = {peor1:.2e}); M > L en {f2} (mín. (L−M)/L = {peor2:.2e})")
