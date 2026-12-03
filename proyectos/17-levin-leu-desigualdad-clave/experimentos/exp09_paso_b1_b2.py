"""exp09: b = 2 vía el Teorema B aplicado a la posición α_2 = 1 con s1 (la posición α_1) fija.
Por el Teorema B en C∖{s1} (cuyo elemento máximo es t(s1) = 1, o 2 si s1 = 1):
  R <= I := Σ_{s1} [u_{s1}^{α_1} u(C∖s1)/e_2(C)] Σ_{T′ ⊂ C∖s1, |T′| = m−1, T′ ∋ t(s1)} φ(T′),
  φ(T′) = Σ_{s0 ∈ T′} (u_{s0}/u(T′)) Π(T′∖s0),  Π = perm(α_3..α_m).
Se testea si I <= L (si valiera, b = 2 se reduce a ese segundo paso)."""
import itertools, math, sys
import numpy as np
from exp01_reduccion import perm, esym

def RIL(u, al, c, m):
    Ts = list(itertools.combinations(range(c), m))
    R = sum(perm(T, u, al) for T in Ts) / esym(u, 2)
    L = sum(perm(T, u, al) / esym([u[j] for j in T], 2) for T in Ts if 0 in T and 1 in T)
    rest = al[2:]
    def Pi(V): return perm(V, u, rest) if V else 1.0
    def phi(Tp): return sum(u[s0] / sum(u[j] for j in Tp) * Pi(tuple(x for x in Tp if x != s0)) for s0 in Tp)
    I = 0; U = sum(u)
    for s1 in range(c):
        t = 0 if s1 != 0 else 1
        otros = [j for j in range(c) if j != s1]
        tot = sum(phi(Tp) for Tp in itertools.combinations(otros, m - 1) if t in Tp)
        I += u[s1] ** al[0] * (U - u[s1]) / esym(u, 2) * tot
    return R, I, L

if __name__ == "__main__":
    rng = np.random.default_rng(9); N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    f1 = f2 = 0; p1 = p2 = np.inf
    for t in range(N):
        c = int(rng.integers(4, 7)); m = int(rng.integers(3, c))
        u = sorted(np.exp(rng.exponential(rng.choice([0.05, 0.3, 1, 3, 6]), c)), reverse=True)
        al = [1 + rng.exponential(rng.choice([0.05, 1, 5])), 1.0] + sorted(np.maximum(rng.uniform(0, 1, m - 2) ** rng.choice([0.2, 1, 5]), 1e-6), reverse=True)
        R, I, L = RIL(u, al, c, m)
        d1, d2 = (I - R) / abs(I), (L - I) / abs(L)
        p1, p2 = min(p1, d1), min(p2, d2); f1 += d1 < -1e-12; f2 += d2 < -1e-12
    print(f"{N} casos b = 2: R > I en {f1} (mín {p1:.2e}; debe ser 0 por el Teorema B); I > L en {f2} (mín (L−I)/L = {p2:.2e})")
