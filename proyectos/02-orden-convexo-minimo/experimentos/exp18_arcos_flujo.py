"""Experimento 18: ¿alcanza apilar los F_i como arcos en algún orden y después elegir G_i por flujo?
Para leyes decrecientes en {0,1,2} con mu>2: F_i arcos consecutivos en el círculo [0,1) (N_F en {b,b+1}),
G_i subconjunto de F_i elegido por un LP de flujo por átomos, con S=N_F+N_G en {c,c+1} punto a punto
(dentro de cada átomo se apila, así que basta la cota fraccionaria W_a en [lo_a,hi_a]).
Se prueban todos los órdenes de apilado y se cuenta en cuántos casos alguno funciona."""
import itertools, random, sys
import numpy as np
from scipy import optimize
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 5)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
N = int(sys.argv[3]) if len(sys.argv) > 3 else 300

def ley():
    w = sorted([rng.randint(1, 30) for _ in range(3)], reverse=True); s = sum(w)
    return tuple(x / s for x in w)

def factible(ms, orden):
    al = [m[1] + m[2] for m in ms]; q = [m[2] for m in ms]
    mu = sum(m[1] + 2 * m[2] for m in ms); c = int(np.floor(mu + 1e-12))
    # arcos: posiciones acumuladas mod 1
    cortes = {0.0, 1.0}; arcos = {}
    pos = 0.0
    for i in orden:
        a, e = pos, pos + al[i]
        segs = []
        while e > a + 1e-15:
            ini = a % 1.0; fin = min(ini + (e - a), 1.0)
            segs.append((ini, fin)); cortes |= {ini, fin}; a += fin - ini
        arcos[i] = segs; pos = e
    cs = sorted(cortes)
    atomos = [(cs[j], cs[j + 1]) for j in range(len(cs) - 1) if cs[j + 1] - cs[j] > 1e-13]
    cubre = [[i for i in range(len(ms)) if any(s <= a0 + 1e-13 and a1 <= f + 1e-13 for s, f in arcos[i])] for a0, a1 in atomos]
    # variables g_{i,a}
    var = [(i, j) for j, cov in enumerate(cubre) for i in cov]
    if not var: return False
    A_eq = [[1.0 if v[0] == i else 0 for v in var] for i in range(len(ms))]
    A_ub, b_ub = [], []
    for j, cov in enumerate(cubre):
        lam = atomos[j][1] - atomos[j][0]; nf = len(cov)
        lo, hi = c - nf, c + 1 - nf
        fila = [1.0 if v[1] == j else 0 for v in var]
        A_ub.append(fila); b_ub.append(hi * lam + 1e-12)
        A_ub.append([-x for x in fila]); b_ub.append(-lo * lam + 1e-12)
    bounds = [(0, atomos[v[1]][1] - atomos[v[1]][0]) for v in var]
    r = optimize.linprog(np.zeros(len(var)), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=q, bounds=bounds, method="highs")
    return r.status == 0

malos = 0; algun = 0; desc = 0; probados = 0
while probados < N:
    ms = [ley() for _ in range(n)]
    mu = sum(m[1] + 2 * m[2] for m in ms)
    if mu <= 2: continue
    probados += 1
    oks = [factible(ms, o) for o in itertools.permutations(range(n))]
    if any(oks): algun += 1
    else: malos += 1; print("NINGUN ORDEN", [tuple(round(x, 3) for x in m) for m in ms], round(mu, 3))
    # orden por alpha decreciente
    al = [m[1] + m[2] for m in ms]
    if factible(ms, sorted(range(n), key=lambda i: -al[i])): desc += 1
print(f"n={n} probados={probados} algun_orden={algun} ninguno={malos} orden_alpha_desc={desc}")
