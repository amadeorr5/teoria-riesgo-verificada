"""exp05: búsqueda de contraejemplos "lindos" (datos en grillas racionales chicas) a □⁻ = min(J, S), n = 2.
h_i cóncavas lineales por tramos con quiebres en la grilla 1/G y valores en la grilla 1/G; x enteros chicos;
p en la grilla 1/G. Compara el mínimo sobre las K! permutaciones de bloques (fórmula C(q), PRUEBA.md §3)
con min(J, S). Guarda los mejores en exp05_mejores.txt.
uso: exp05_busqueda_racional.py intentos semilla K G"""
import numpy as np, itertools, sys
N = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); K = int(sys.argv[3]); G = int(sys.argv[4])
perms = list(itertools.permutations(range(K))); sigs = [np.array(s) for s in itertools.product(range(2), repeat=K)]

def h_grilla():
    while True:
        k = int(rng.integers(1, 3)); xs = np.sort(rng.choice(np.arange(1, G), k, replace=False)); xs = np.concatenate([[0], xs, [G]])
        ys = np.concatenate([[0], np.sort(rng.choice(np.arange(1, G), k, replace=False)), [G]])
        pend = np.diff(ys) / np.diff(xs)
        if np.all(np.diff(pend) < 0): return xs / G, ys / G

def C_perm(h1, h2, xv, pv, perm):
    v = xv[list(perm)]; m = pv[list(perm)]; T = 1 - np.cumsum(m); c = v[0]
    for j in range(K - 1):
        d = v[j + 1] - v[j]
        c += d * np.interp(T[j], *h1) if d > 0 else d * (1 - np.interp(1 - T[j], *h2))
    return c

def JS(hs, xv, pv):
    J = S = np.inf
    for s in sigs:
        j = xv[0] + sum((xv[k] - xv[k - 1]) * sum(np.interp(pv[k:][s[k:] == i].sum(), *hs[i]) for i in range(2)) for k in range(1, K))
        sc = xv[-1] - sum((xv[k] - xv[k - 1]) * sum(1 - np.interp(1 - pv[:k][s[:k] == i].sum(), *hs[i]) for i in range(2)) for k in range(1, K))
        J = min(J, j); S = min(S, sc)
    return J, S

mejores = []
for t in range(N):
    hs = [h_grilla(), h_grilla()]; xv = np.sort(rng.choice(np.arange(0, 3 * K), K, replace=False)).astype(float)
    cnt = 1 + rng.multinomial(G - K, np.ones(K) / K); pv = cnt / G
    J, S = JS(hs, xv, pv); F = min(J, S)
    m, pb = min((C_perm(hs[0], hs[1], xv, pv, q), q) for q in perms)
    if m < F - 1e-9: mejores.append((F - m, hs, list(xv), list(cnt), pb))
mejores.sort(key=lambda z: -z[0])
with open(f'exp05_mejores_K{K}_G{G}.txt', 'w', encoding='utf-8') as f:
    f.write(f"{N} intentos, K={K}, G={G}: {len(mejores)} contraejemplos\n")
    for gap, hs, xv, cnt, pb in mejores[:20]:
        f.write(f"gap={gap:.6f} h1: x={list(np.round(hs[0][0]*G).astype(int))} y={list(np.round(hs[0][1]*G).astype(int))} | h2: x={list(np.round(hs[1][0]*G).astype(int))} y={list(np.round(hs[1][1]*G).astype(int))} (/{G}) | X={xv} | cuentas={cnt} (/{G}) | perm={pb}\n")
print(f"K={K} G={G}: {len(mejores)} contraejemplos en {N}; mejor gap {mejores[0][0] if mejores else 0}")
