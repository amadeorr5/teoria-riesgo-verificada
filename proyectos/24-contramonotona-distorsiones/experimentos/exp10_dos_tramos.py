"""exp10: n = 2 con h_1, h_2 de dos tramos (un solo quiebre cada una), que se cruzan (rechazo si no).
DP exacta (exp07) contra min(J, S); vuelca las fallas a exp10_fallas_semilla<s>.json.
uso: exp10_dos_tramos.py casos semilla Kmin Kmax"""
import numpy as np, sys, json
import exp07_dp_cruces as E
C = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); KMIN = int(sys.argv[3]); KMAX = int(sys.argv[4])
def h2t():
    while True:
        a, b = rng.random(2)
        if b > a: return np.array([0, a, 1.0]), np.array([0, b, 1.0])  # pendientes b/a > (1−b)/(1−a)
fallas = []
for c in range(C):
    while True:
        h1, h2 = h2t(), h2t()
        if E.cruces(h1, h2) >= 1: break
    K = int(rng.integers(KMIN, KMAX + 1)); x = np.sort(rng.choice(40, K, replace=False)).astype(float); p = rng.dirichlet(np.ones(K))
    v, orden = E.dp(h1, h2, x, p); J, S = E.JS(h1, h2, x, p); F = min(J, S)
    if v < F - 1e-9:
        fallas.append({'h1': [list(h1[0]), list(h1[1])], 'h2': [list(h2[0]), list(h2[1])], 'x': list(x), 'p': list(p), 'perm': [int(k) for k in orden]})
        print(f"caso {c}: K={K} dif={F - v:.2e} orden={[int(x[k]) for k in orden]} extremos={E.extremos([x[k] for k in orden])}", flush=True)
json.dump(fallas, open(f'exp10_fallas_semilla{sys.argv[2]}.json', 'w'), indent=0)
print(f"dos tramos (con cruce): {len(fallas)} fallas en {C} casos (K = {KMIN}..{KMAX})")
