"""exp03: n = 2, búsqueda exacta.
Representación (prueba en PRUEBA.md, §3): toda asignación contramonótona (X_1, X_2) de X se escribe
X_1 = q_1(U), X_2 = −q_2(U) con q_1, q_2 crecientes; q = q_1 − q_2 es un reordenamiento de X, y el costo
mínimo para un q dado es
    C(q) = q(0) + Σ_{subidas en v} Δ·h_1(1 − v) − Σ_{bajadas en v} Δ·h̃_2(1 − v).
(i)   valida C(q) contra el PL por orden (sin la fórmula) en secuencias de celdas al azar;
(ii)  para X con K átomos, compara min_q C(q) sobre secuencias de celdas (cada átomo partido en cuentas,
      todas las secuencias distintas) y sobre permutaciones de bloques enteros (K ≤ 8) con min(J, S);
(iii) casos "no triviales": min(J, S) < min_i ρ_{h_i}(X) (repartir conviene estrictamente).
uso: exp03_n2_exacto.py casos semilla K_max cuentas_max"""
import numpy as np, itertools, sys
from scipy.optimize import linprog
from sympy.utilities.iterables import multiset_permutations
VOLCAR = int(sys.argv[5]) if len(sys.argv) > 5 else -1; C = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); KMAX = int(sys.argv[3]); CMAX = int(sys.argv[4])

def h_azar(eps=None):
    k = rng.integers(1, 4); xs = np.concatenate([[0], np.sort(rng.random(k)), [1]]); seg = np.diff(xs)
    pend = np.sort(rng.random(k + 1) * 3)[::-1] + 0.05
    if eps is not None: pend = 1 + eps * (pend - pend.mean())
    pend = np.sort(pend)[::-1]; pend /= (pend * seg).sum(); ys = np.concatenate([[0], np.cumsum(pend * seg)])
    f = lambda t: np.interp(t, xs, ys); f.xs = xs; f.ys = ys; return f

def costo_seq(h1, h2, vals, masas):
    """C(q) para la secuencia de bloques (vals[j], masas[j]) en orden de U."""
    T = 1 - np.cumsum(masas)  # masa a la derecha del final de cada bloque
    c = vals[0]
    for j in range(len(vals) - 1):
        d = vals[j + 1] - vals[j]
        if d > 0: c += d * h1(T[j])
        elif d < 0: c += d * (1 - h2(1 - T[j]))  # −|d|·h̃_2(T), h̃_2(t) = 1 − h_2(1 − t)
    return c

def lp_seq(h1, h2, vals, masas):
    M = len(vals); ini = np.concatenate([[0], np.cumsum(masas)[:-1]]); fin = ini + masas
    w1 = np.array([h1(1 - ini[j]) - h1(1 - fin[j]) for j in range(M)])
    w2 = np.array([h2(fin[j]) - h2(ini[j]) for j in range(M)])
    c = w1 - w2; const = (w2 * vals).sum(); A = []; b = []
    for a in range(M - 1):
        r = np.zeros(M); r[a] = 1; r[a + 1] = -1; A.append(r); b.append(0)
        r = np.zeros(M); r[a] = 1; r[a + 1] = -1; A.append(r); b.append(vals[a] - vals[a + 1])
    lp = linprog(c, A_ub=np.array(A), b_ub=np.array(b), bounds=[(None, None)] * M, method='highs')
    return lp.fun + const if lp.status == 0 else -np.inf

def rho(h, xv, pv):
    S = np.cumsum(pv[::-1])[::-1]; return xv[0] + sum((xv[k] - xv[k - 1]) * h(S[k]) for k in range(1, len(xv)))

def JS(hs, xv, pv):
    K = len(xv); J = np.inf; S = np.inf
    for sig in itertools.product(range(2), repeat=K):
        sig = np.array(sig)
        j = xv[0] + sum((xv[k] - xv[k - 1]) * sum(hs[i](pv[k:][sig[k:] == i].sum()) for i in range(2)) for k in range(1, K))
        s = xv[-1] - sum((xv[k] - xv[k - 1]) * sum(1 - hs[i](1 - pv[:k][sig[:k] == i].sum()) for i in range(2)) for k in range(1, K))
        J = min(J, j); S = min(S, s)
    return J, S

# (i) validación de la fórmula contra el PL
peor = 0
for t in range(300):
    hs = [h_azar(), h_azar()]; M = int(rng.integers(3, 9)); vals = rng.integers(0, 6, M).astype(float); masas = rng.dirichlet(np.ones(M))
    peor = max(peor, abs(costo_seq(hs[0], hs[1], vals, masas) - lp_seq(hs[0], hs[1], vals, masas)))
print(f"(i) fórmula C(q) vs PL por orden, 300 secuencias al azar: máx |dif| = {peor:.2e}", flush=True)

# (ii)-(iii)
n_notriv = 0; peor_bloques = np.inf; peor_celdas = np.inf
for c in range(C):
    for intento in range(200):
        K = int(rng.integers(4, KMAX + 1)); hs = [h_azar([None, 0.3, 0.05][c % 3]) for _ in range(2)]
        xv = np.sort(rng.choice(np.arange(0, 30), K, replace=False)).astype(float); pv = rng.dirichlet(np.ones(K))
        J, S = JS(hs, xv, pv); F = min(J, S); R = min(rho(h, xv, pv) for h in hs)
        if F < R - 1e-6: break
    notriv = F < R - 1e-6; n_notriv += notriv
    mb, pb = min((costo_seq(hs[0], hs[1], xv[list(p)], pv[list(p)]), p) for p in itertools.permutations(range(K)))
    if c == VOLCAR:
        import json
        json.dump({'h1': [list(hs[0].xs), list(hs[0].ys)], 'h2': [list(hs[1].xs), list(hs[1].ys)], 'x': list(xv), 'p': list(pv),
                   'perm': list(pb), 'C': mb, 'J': J, 'S': S}, open(f'exp04_caso{c}_semilla{sys.argv[2]}.json', 'w'), indent=1)
        print('volcado', pb, mb, J, S); sys.exit()
    # celdas: cada átomo en a lo sumo 'cuentas' piezas iguales, todas las secuencias distintas (K ≤ 5)
    mc = np.nan
    if K <= 5 and CMAX * K <= 12:
        cnt = np.minimum(1 + rng.multinomial(CMAX * K - K, np.ones(K) / K), CMAX)
        etiquetas = np.repeat(np.arange(K), cnt); mc = np.inf
        for seq in multiset_permutations(list(etiquetas)):
            seq = np.array(seq); mc = min(mc, costo_seq(hs[0], hs[1], xv[seq], pv[seq] / cnt[seq]))
            if mc < F - 1e-9: break
        peor_celdas = min(peor_celdas, mc - F)
    peor_bloques = min(peor_bloques, mb - F)
    marca = "  <-- CONTRAEJEMPLO" if min(mb, mc if mc == mc else np.inf) < F - 1e-9 else ""
    print(f"caso {c}: K={K} no trivial={notriv}: J={J:.6f} S={S:.6f} min ρ_i={R:.6f} | bloques {mb - F:.2e} | celdas {mc - F:.2e}{marca}", flush=True)
print(f"no triviales: {n_notriv}/{C}; mín(bloques − fórmula) = {peor_bloques:.3e}; mín(celdas − fórmula) = {peor_celdas:.3e}")
