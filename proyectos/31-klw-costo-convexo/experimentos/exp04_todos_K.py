"""exp04: variante con M = todas las probabilidades sobre 2^[n] (max sobre TODO K no vacío), y F no uniforme.
LP en pesos por órbita (intercambiable, sin pérdida por simetría): min t s.a. E f(S_k) <= t para k en KS.
Compara el óptimo sobre todos los acoplamientos con el óptimo sobre JM. Numérico (HiGHS); los casos con brecha se certifican aparte."""
import itertools, sys
from math import comb
import numpy as np
from scipy.optimize import linprog

def lp(n, vals, p, f, KS, solo_jm, c):
    orbs = [o for o in itertools.combinations_with_replacement(range(len(vals)), n)
            if (not solo_jm) or abs(sum(vals[i] for i in o) - c) < 1e-9]
    if not orbs: return None
    N = len(orbs)
    A_eq = [[o.count(a) / n for o in orbs] + [0] for a in range(len(vals))]; b_eq = list(p)
    A_ub = []
    for k in KS:
        row = []
        for o in orbs:
            row.append(sum(f(sum(vals[o[i]] for i in K)) for K in itertools.combinations(range(n), k)) / comb(n, k))
        A_ub.append(row + [-1])
    r = linprog([0] * N + [1], A_ub=A_ub, b_ub=[0] * len(KS), A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * N + [(None, None)], method='highs')
    return r.fun if r.status == 0 else None

if __name__ == "__main__":
    rng = np.random.default_rng(1)
    fams = []
    for t in np.arange(-2, 8.5, 0.5):
        fams.append((f"(x-{t})_+", (lambda t: lambda x: max(0.0, x - t))(t)))
    for t in (0.3, 0.7, 1.0):
        fams.append((f"exp({t}x)", (lambda t: lambda x: np.exp(t * x))(t)))
    casos = [(3, [0, 1, 2], [1/3] * 3), (3, [0, 1, 2, 3, 4], [.2] * 5), (4, [0, 1, 2, 3], [.25] * 4), (4, [0, 1, 2], [1/3] * 3),
             (3, [0, 1, 2], [0.25, 0.5, 0.25]), (3, [0, 1, 3], None), (5, [0, 1, 2], [0.2, 0.6, 0.2])]
    for n, vals, p in casos:
        if p is None:  # 3-CM con soporte {0,1,3}: mezcla de órbitas (0,1,3)... media 4/3
            p = [1/3, 1/3, 1/3]
        c = n * sum(a * b for a, b in zip(vals, p))
        if lp(n, vals, p, lambda x: 0.0, [n], True, c) is None:
            print(f"n={n} soporte={vals} p={p}: no es n-CM con estas órbitas, se omite"); continue
        for KSname, KS in (("todos los K", list(range(1, n + 1))),) + tuple((f"|K|={k}", [k]) for k in range(2, n)):
            gaps = []
            for name, f in fams:
                a = lp(n, vals, p, f, KS, False, c); b = lp(n, vals, p, f, KS, True, c)
                if b - a > 1e-7: gaps.append(f"{name}: {a:.6f} < {b:.6f}")
            print(f"n={n} soporte={vals} p={[round(x,3) for x in p]} {KSname}: {len(gaps)} brechas de {len(fams)}" + ("" if not gaps else "  ->  " + "; ".join(gaps[:6])), flush=True)
