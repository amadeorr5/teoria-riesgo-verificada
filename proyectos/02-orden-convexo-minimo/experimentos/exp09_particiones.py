"""Experimento 09: ¿m_k = cota por particiones? (pmf decrecientes)

Cota recursiva: para un grupo J de riesgos,  B_J(k) = max{ (E S_J - k)_+ ,  max sobre particiones
propias {J_1..J_r} de J de  sum_g B_{J_g}(k) },  con B_{i}(k) = E(X_i - k)_+.
Es válida por superaditividad de (.-k)_+ en R>=0 (k >= 0) y Jensen. Se compara con m_k exacto (LP).
Para pares además se usa el mínimo exacto (contramonótono).
"""
import itertools, random, sys
from functools import lru_cache
from fractions import Fraction as Fr
from lp_comun import gap, armar, mk_todos
import exp08_decrecientes as E8

def particiones(s):
    s = list(s)
    if len(s) == 1:
        yield [s]; return
    first, rest = s[0], s[1:]
    for p in particiones(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i+1:]
        yield [[first]] + p

def cota(margs, k, exacto_pares=True):
    @lru_cache(None)
    def B(J):
        if len(J) == 1:
            return float(E8.sl(margs[J[0]], k))
        if len(J) == 2 and exacto_pares:
            return mk_todos([margs[J[0]], margs[J[1]]])[k] if k <= len(margs[J[0]]) + len(margs[J[1]]) - 2 else 0.0
        best = max(float(sum(E8.sl(margs[i], 0) for i in J)) - k, 0.0)
        for p in particiones(J):
            if len(p) > 1:
                best = max(best, sum(B(tuple(sorted(g))) for g in p))
        return best
    return B(tuple(range(len(margs))))

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    clase = sys.argv[3] if len(sys.argv) > 3 else "dec"
    E8.rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 9)
    fallas = 0
    for it in range(N):
        Ls = [E8.rng.randint(2, 5) for _ in range(n)]
        margs = [E8.decreciente(L) for L in Ls]
        mk = mk_todos(margs)
        mal = [(k, round(mk[k], 5), round(cota(margs, k), 5)) for k in mk if abs(mk[k] - cota(margs, k)) > 1e-7]
        if mal:
            fallas += 1
            if fallas <= 3:
                print("FALLA", [[str(p) for p in f] for f in margs], mal)
    print(f"n={n}: {fallas} fallas de la cota por particiones en {N}")
