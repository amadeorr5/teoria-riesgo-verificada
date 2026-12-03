# Funciones de tri_03_reduccion.py (copiadas tal cual) para importarlas.
import itertools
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

