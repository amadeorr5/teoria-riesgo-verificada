"""exp12: Proposición E (PRUEBA §9). Para todo K ⊂ N, en el modelo V (α_1 = … = α_b = 1, |V| = p >= 1):
  Σ_{V ⊂ B∪K} ν_L(V) >= Σ_{V ⊂ B∪K} ν_R(V).
Se chequea numéricamente la desigualdad y la identidad de Vandermonde usada en la prueba:
  Σ_{V⊂B∪K} ν_R(V) = E[C(|K| + |S∩Z|, p)],  Z = N∖K,  S ~ CB_b(u)."""
import itertools, math
import numpy as np
from exp05_modeloV import medidas

rng = np.random.default_rng(12); mal = tot = 0; err = 0
for t in range(150):
    c = int(rng.integers(4, 8)); b = int(rng.integers(1, c - 1)); p = int(rng.integers(1, c - b)); m = b + p
    u = sorted(np.exp(rng.exponential(rng.choice([0.3, 1, 3]), c)), reverse=True)
    N, nuL, nuR = medidas(u, c, b, m)
    Ss = list(itertools.combinations(range(c), b)); w = np.array([math.prod(u[i] for i in S) for S in Ss]); w /= w.sum()
    for r in range(c - b + 1):
        for K in itertools.combinations(range(b, c), r):
            A = set(range(b)) | set(K); Z = set(range(b, c)) - set(K)
            l = sum(x for V, x in zip(N, nuL) if set(V) <= A); rr = sum(x for V, x in zip(N, nuR) if set(V) <= A)
            van = sum(wi * math.comb(len(K) + len(set(S) & Z), p) for S, wi in zip(Ss, w))
            err = max(err, abs(van - rr)); tot += 1; mal += l < rr * (1 - 1e-12) - 1e-15
print(f"Proposición E: {mal} fallas en {tot} pares (u, K); error de la identidad de Vandermonde {err:.1e}")
