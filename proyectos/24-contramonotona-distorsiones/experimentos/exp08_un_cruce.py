"""exp08: n = 2 con h_1, h_2 que se cruzan exactamente una vez (rechazo). DP exacta (exp07) contra min(J, S).
Los casos con min_π C < min(J, S) se vuelcan a exp08_fallas_semilla<s>.json para el chequeo exacto (exp09).
uso: exp08_un_cruce.py casos semilla Kmin Kmax"""
import numpy as np, sys, json
args = sys.argv
import exp07_dp_cruces as E
C = int(args[1]); E.rng = rng = np.random.default_rng(int(args[2])); KMIN = int(args[3]); KMAX = int(args[4])
fallas = []; n = 0
for c in range(C):
    eps = [None, 0.3, 0.1][c % 3]
    while True:
        h1, h2 = E.h_azar(eps), E.h_azar(eps)
        if E.cruces(h1, h2) == 1: break
    K = int(rng.integers(KMIN, KMAX + 1)); x = np.sort(rng.choice(40, K, replace=False)).astype(float); p = rng.dirichlet(np.ones(K))
    v, orden = E.dp(h1, h2, x, p); J, S = E.JS(h1, h2, x, p); F = min(J, S)
    if v < F - 1e-9:
        fallas.append({'h1': [list(h1[0]), list(h1[1])], 'h2': [list(h2[0]), list(h2[1])], 'x': list(x), 'p': list(p), 'perm': [int(k) for k in orden], 'C': v, 'J': J, 'S': S})
        print(f"caso {c}: K={K} DP={v:.6f} min(J,S)={F:.6f} dif={F - v:.2e} orden={[int(x[k]) for k in orden]} extremos={E.extremos([x[k] for k in orden])}", flush=True)
json.dump(fallas, open(f'exp08_fallas_semilla{args[2]}.json', 'w'), indent=0)
print(f"un cruce: {len(fallas)} fallas en {C} casos (K = {KMIN}..{KMAX})")
