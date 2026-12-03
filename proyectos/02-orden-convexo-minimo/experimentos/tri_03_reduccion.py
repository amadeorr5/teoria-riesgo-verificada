# Proyecto 02, triangulo_uniformes.md: chequeo combinatorio del Lema de reducción R.
# Familia: uniformes k_1..k_n (n >= 3) y W = lam U_a + (1-lam) U_b, media total M entera.
# (N): max(k, b) <= M  y  M <= S - l_i para todo l_i (S = suma de k's y b).
# Movidas (fusiones, dirección libre):
#  m1: (U_p, U_q) -> j + U_{p+q-2j}, 0 <= j <= min(p,q), M -> M - j
#  m2: (U_k, W) -> j + mezcla(a+k-2j, b+k-2j) con el mismo lam, 0 <= j <= min(k,a), M -> M - j
# Pregunta: ¿toda familia (N) con n >= 3 uniformes tiene una movida que deja otra familia (N)?
# Además registra si alcanza con una movida canónica (m1 con los dos k más chicos, j mínimo).
import sys, itertools
Kmax, nmax, bmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])

def cumpleN(ks, b, M):
    ls = list(ks) + [b]; S = sum(ls)
    return max(ls) <= M and all(M <= S - l for l in ls)

def movidas(ks, a, b, M):
    ks = list(ks)
    for i, j_ in itertools.combinations(range(len(ks)), 2):
        p, q = sorted((ks[i], ks[j_])); resto = [k for t, k in enumerate(ks) if t not in (i, j_)]
        for j in range(0, p + 1):
            yield ('m1', p, q, j), sorted(resto + [p + q - 2 * j]), a, b, M - j
    for i in range(len(ks)):
        k = ks[i]; resto = ks[:i] + ks[i + 1:]
        for j in range(0, min(k, a) + 1):
            yield ('m2', k, j), sorted(resto), a + k - 2 * j, b + k - 2 * j, M - j

tot = sin = 0; no_canon_n = {}; ejemplos = []
for n in range(3, nmax + 1):
    for ks in itertools.combinations_with_replacement(range(0, Kmax + 1), n):
        for b in range(1, bmax + 1):
            for a in range(b):
                d = b - a
                for t in range(1, d):
                    if (sum(ks) + a + t) % 2: continue
                    M = (sum(ks) + a + t) // 2
                    if not cumpleN(ks, b, M): continue
                    tot += 1
                    buenas = [mv for mv, ks2, a2, b2, M2 in movidas(ks, a, b, M) if cumpleN(ks2, b2, M2)]
                    if not buenas:
                        sin += 1; ejemplos.append((ks, a, b, t, M))
                    p, q = sorted(ks)[:2]
                    if not any(mv[0] == 'm1' and (mv[1], mv[2]) == (p, q) for mv in buenas):
                        no_canon_n[n] = no_canon_n.get(n, 0) + 1
print(f'Kmax={Kmax}, n<= {nmax}, b<= {bmax}: familias (N) = {tot}; sin movida = {sin}; sin la fusión canónica (m1 con los dos k más chicos), por número de uniformes = {no_canon_n}')
for e in ejemplos[:int(sys.argv[4]) if len(sys.argv) > 4 else 10]: print('  sin movida:', e)
